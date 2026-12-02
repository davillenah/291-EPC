"""The DC string cable of a plant (PV-15): the smallest section of the reference table that carries the design current and keeps the voltage drop under the limit.

Research-Derived, Pending Verification: the ampacity table, the ambient factors and the two design values come from `data/dc_cable_reference.json`, found by research and not from a
standard the owner supplied (the file lists its sources and doubts; the norm register has one record for each value, all `pending`). Only the sections the table has a value for are
tried (today 4, 6 and 10 mm2); a string that needs more is reported as not sized, never extrapolated. Parallel conductors are not calculated (PRB-04).

The function is called with all its data: the cable length, the ambient temperature and the installation come from the engineer; the resistance of each section at the conductor
temperature comes from the caller (`resistance_ohm_km`, the AC sizing engine knows it); the factor of Isc is the one of `params.json` (`strings.isc_factor`, one datum, ADR-0012).
    design current = isc_factor x Isc                       must not exceed the ampacity x ambient factor
    drop %         = 2 x L x R x Imp / (n_series x Vmp)     two conductors (out and back), at the operating current
"""
import json
from functools import lru_cache
from typing import Any, Dict, Mapping, Optional

from epc_pv import config
from epc_pv.messages import text
from epc_pv.model import PvError

REFERENCE = config.HERE / "data" / "dc_cable_reference.json"
INSTALLATIONS = {"free_in_air": "free_in_air", "single_on_surface": "single_cable_on_surface", "touching_on_surface": "two_loaded_cables_touching_on_surface"}


@lru_cache(maxsize=None)
def reference() -> Dict[str, Any]:
    """The research-derived reference of the DC cable (pending review)."""
    return json.loads(REFERENCE.read_text(encoding="utf-8"))


def ambient_factor(ambient_c: float) -> float:
    """The factor of the ambient temperature: the one of the next column up (no interpolation); an error above the last column."""
    table = reference()["ambient_factor"]
    columns = [(60.0, table["up_to_60"])] + [(float(k), table[k]) for k in ("70", "80", "90")]
    for limit, factor in columns:
        if ambient_c <= limit:
            return factor
    raise PvError("err_dc_cable_ambient", ambient_c=ambient_c, limit_c=int(columns[-1][0]))


def sections(installation: str) -> list:
    """The sections (mm2) the table has an ampacity for, with that installation, in order; the caller gives the resistance of each."""
    if installation not in INSTALLATIONS:
        raise PvError("err_dc_cable_installation", installation=installation, options=", ".join(INSTALLATIONS))
    return sorted(int(s) for s in reference()["ampacity_a_at_60c_ambient"][INSTALLATIONS[installation]])


def conductor_temp_c() -> float:
    """The conductor temperature the resistance of the cable is taken at for the voltage drop (a design default of the reference, pending review)."""
    return float(reference()["design"]["conductor_temp_c_for_drop"])


def _positive(value: Any, field: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or value <= 0:
        raise PvError("err_dc_cable_number", field=field)
    return float(value)


def _cable_inputs(string: Mapping[str, float], length_m: float, installation: str):
    """(length, isc, imp, vmp, n): the validated inputs of one string cable, checked in the same order as always."""
    if installation not in INSTALLATIONS:
        raise PvError("err_dc_cable_installation", installation=installation, options=", ".join(INSTALLATIONS))
    length = _positive(length_m, "length_m")
    isc, imp, vmp, n = (_positive(string[k], k) for k in ("isc_a", "imp_a", "vmp_v", "n_series"))
    return length, isc, imp, vmp, n


def _first_fit(sections, table, k_amb, length, resistance_ohm_km, imp, n, vmp, design, limit):
    """(first section that fits or None, everything tried as (section, ampacity, drop))."""
    tried = []
    for s in sections:
        ampacity = table[str(s)] * k_amb
        drop = 100.0 * 2.0 * length * resistance_ohm_km[s] / 1000.0 * imp / (n * vmp)
        tried.append((s, ampacity, drop))
        if ampacity >= design and drop <= limit:
            return tried[-1], tried
    return None, tried


def _not_sized(tried, sections, design, limit, length, k_amb, installation, factor, ref):
    """The answer when no section of the table fits."""
    last = tried[-1] if tried else (None, None, None)
    reason = "the ampacity of the largest section is below the design current" if last[1] is not None and last[1] < design else "the voltage drop of the largest section is above the limit"
    return {"ok": False, "section_mm2": None, "design_current_a": round(design, 2), "ampacity_a": None if last[1] is None else round(last[1], 1), "ambient_factor": k_amb,
            "drop_pct": None if last[2] is None else round(last[2], 3), "limit_pct": limit, "installation": installation, "isc_factor": factor, "largest_checked_mm2": last[0],
            "reason": reason, "message": text("dc_cable_not_sized", sections=", ".join(str(s) for s in sections), design_a=round(design, 1), limit_pct=limit, length_m=length, reason=reason),
            "label": ref["label"], "status": ref["status"]}


def _trace(section, table, resistance_ohm_km, given, design, ampacity, drop, limit):
    """What a calculation memorandum needs to show the arithmetic of the chosen section: the inputs as the function used them, the resistance and the temperature it was taken at, the ampacity of the
    table before the ambient factor, and the two margins (drop under its limit, ampacity over the design current)."""
    length, isc, imp, vmp, n, ambient = given
    return {"inputs": {"length_m": length, "ambient_c": ambient, "isc_a": isc, "imp_a": imp, "vmp_v": vmp, "n_series": int(n)}, "resistance_ohm_km": resistance_ohm_km[section],
            "conductor_temp_c": conductor_temp_c(), "ampacity_table_a": table[str(section)], "drop_margin_pct": round(limit - drop, 3), "ampacity_margin_a": round(ampacity - design, 1)}


def size_string_cable(string: Mapping[str, float], *, length_m: float, ambient_c: float, installation: str, resistance_ohm_km: Mapping[int, float],
                      isc_factor: Optional[float] = None, max_drop_pct: Optional[float] = None) -> Dict[str, Any]:
    """The cable of one string. `string`: isc_a, imp_a, vmp_v (of the module) and n_series. `resistance_ohm_km`: {section mm2: ohm/km at the conductor temperature}.
    Returns {ok, section_mm2, design_current_a, ampacity_a, ambient_factor, drop_pct, limit_pct, ...}; `ok` False (and `section_mm2` None) when no section of the table fits."""
    length, isc, imp, vmp, n = _cable_inputs(string, length_m, installation)
    ref = reference()
    factor = float(isc_factor if isc_factor is not None else config.params()["strings"]["isc_factor"])
    limit = float(max_drop_pct if max_drop_pct is not None else ref["design"]["max_drop_pct"])
    k_amb = ambient_factor(float(ambient_c))
    table = ref["ampacity_a_at_60c_ambient"][INSTALLATIONS[installation]]
    sections = sorted(int(s) for s in table if int(s) in resistance_ohm_km)
    design = factor * isc
    fit, tried = _first_fit(sections, table, k_amb, length, resistance_ohm_km, imp, n, vmp, design, limit)
    if fit is None:
        return _not_sized(tried, sections, design, limit, length, k_amb, installation, factor, ref)
    s, ampacity, drop = fit
    return {"ok": True, "section_mm2": s, "design_current_a": round(design, 2), "ampacity_a": round(ampacity, 1), "ambient_factor": k_amb, "drop_pct": round(drop, 3),
            "limit_pct": limit, "installation": installation, "isc_factor": factor, "label": ref["label"], "status": ref["status"],
            **_trace(s, table, resistance_ohm_km, (length, isc, imp, vmp, n, float(ambient_c)), design, ampacity, drop, limit)}


def string_cable_total_m(strings: int, length_m: float) -> float:
    """Conductor length to buy for `strings` strings whose one-way run is `length_m` (positive and negative conductor: twice the run), in metres. Quantity only; no wastage."""
    if isinstance(strings, bool) or not isinstance(strings, int) or strings < 1:
        raise PvError("err_dc_cable_number", field="strings")
    return round(2.0 * strings * _positive(length_m, "length_m"), 3)
