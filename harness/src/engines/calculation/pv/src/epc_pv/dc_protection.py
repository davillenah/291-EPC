"""The DC string protection of a plant (PV-16): is a string fuse needed, and between which ratings must it lie.

Research-Derived, Pending Verification: the factors come from `data/dc_protection_reference.json`, found by research in secondary sources (no standard text was read); the norm register
has a record for each one, all `pending`. Where the sources disagree (open conflict DGM-05) both readings are kept and the stricter lower bound governs:

    a fuse is needed when       (N - 1) x Isc > I_MOD_MAX_OCPR          N strings in parallel on one input; with one string, never
    the rating lies between     lower = 1.5625 x Isc  (the larger of 1.5 and 1.25 x 1.25: it meets both readings)
                                upper = min(2.4 x Isc, I_MOD_MAX_OCPR)   the module limit only when it is given
    the fuse chosen is          the smallest rating of the maker's list inside the window; the list comes from the engineer (the ratings of the catalogue were not confirmed)

When the module limit is below the lower bound the readings cannot all be met: the result says so (`conflict`) and chooses nothing. Isolators, surge protection, residual current
devices and rapid shutdown are not sized (their rules were not confirmed); `notes()` gives the research findings as text, in English and Spanish.
"""
import json
from functools import lru_cache
from typing import Any, Dict, Iterable, List, Mapping, Optional

from epc_pv import config
from epc_pv.messages import text
from epc_pv.model import PvError

REFERENCE = config.HERE / "data" / "dc_protection_reference.json"


@lru_cache(maxsize=None)
def reference() -> Dict[str, Any]:
    """The research-derived reference of the DC protection (pending review)."""
    return json.loads(REFERENCE.read_text(encoding="utf-8"))


def notes() -> List[Dict[str, Any]]:
    """The qualitative findings (RCD, rapid shutdown, isolator, SPD): [{id, en, es, source}], each Research-Derived, Pending Verification."""
    return [{"id": k, "en": v["en"], "es": v["es"], "source": v["source"]} for k, v in reference()["notes"].items()]


def _number(value: Any, field: str, positive: bool = True) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or (positive and value <= 0):
        raise PvError("err_dc_protection_number", field=field)
    return float(value)


def string_fuse(isc_a: float, strings_in_parallel: int, *, module_max_series_fuse_a: Optional[float] = None, fuse_ratings_a: Optional[Iterable[float]] = None) -> Dict[str, Any]:
    """The string fuse of one input. Returns {fuse_needed (True, False or None when it cannot be told), lower_a, upper_a, selected_a, conflict, reasons, ...}."""
    isc = _number(isc_a, "isc_a")
    if isinstance(strings_in_parallel, bool) or not isinstance(strings_in_parallel, int) or strings_in_parallel < 1:
        raise PvError("err_dc_protection_number", field="strings_in_parallel")
    limit = None if module_max_series_fuse_a is None else _number(module_max_series_fuse_a, "module_max_series_fuse_a")
    ratings = None if fuse_ratings_a is None else sorted(_number(r, "fuse_ratings_a") for r in fuse_ratings_a)
    ref = reference()
    sf = ref["string_fuse"]
    lower = max(sf["lower_factor"]["iec_60364_7_712"], sf["lower_factor"]["nec_690_8_690_9"]) * isc
    upper = sf["upper_factor"]["iec_60364_7_712"] * isc
    upper = upper if limit is None else min(upper, limit)
    reasons: List[str] = []
    if strings_in_parallel == 1:
        needed = False
        reasons.append("one string on the input: no reverse current from other strings")
    elif limit is None:
        needed = None
        reasons.append("give the module maximum series fuse rating (datasheet) to tell whether a fuse is needed")
    else:
        needed = (strings_in_parallel - 1) * isc > limit
        reasons.append(f"({strings_in_parallel} - 1) x Isc = {round((strings_in_parallel - 1) * isc, 2)} A against the module limit {limit} A")
    conflict = upper < lower
    selected = None
    if needed is not False and not conflict and ratings:
        inside = [r for r in ratings if lower <= r <= upper]
        selected = inside[0] if inside else None
        if selected is None:
            reasons.append("no rating of the list lies inside the window")
    elif needed is not False and not ratings:
        reasons.append("give the ratings of the maker's catalogue to choose one")
    if conflict:
        reasons.append("the module limit is below the lower bound: the readings cannot all be met")
    out = {"fuse_needed": needed, "lower_a": round(lower, 2), "upper_a": round(upper, 2), "selected_a": selected, "conflict": conflict, "reasons": reasons,
           "strings_in_parallel": strings_in_parallel, "label": ref["label"], "status": ref["status"]}
    if conflict:
        out["message"] = text("dc_fuse_conflict", lower=round(lower, 2), upper=round(upper, 2))
    return out
