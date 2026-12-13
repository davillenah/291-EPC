"""The lightning and earthing memorandum of an exposed structure (research-derived, pending verification): one call runs the chain and returns the document as data.

Chain: ground flash density -> collection area -> dangerous events -> risk against the tolerable risk (probabilities and losses are the client's) -> rolling sphere and the radius a rod protects ->
touch and step limits -> ground potential rise -> electrodes needed. Every number comes from the functions of this engine and the document says it is Research-Derived, Pending Verification. Pure.
"""
import copy
from typing import Any, Dict, List

from epc_lightning import earthing_safety as earth, risk
from epc_lightning.errors import LightningError
from epc_lightning.messages import text
from epc_lightning.reference import reference, tag

SOURCE_CODES = ("src_record", "src_iec2", "src_iec1", "src_ieee80")
SOURCES = [text(code)["en"] for code in SOURCE_CODES]


def _need(spec: Dict[str, Any], key: str) -> Dict[str, Any]:
    section = spec.get(key)
    if not isinstance(section, dict):
        raise LightningError("err_document", detail=f"`{key}` is missing or not an object")
    return section


def _exposure(spec: Dict[str, Any]) -> Dict[str, Any]:
    s, site = _need(spec, "structure"), _need(spec, "site")
    try:
        ng = site["ng_per_km2_year"] if "ng_per_km2_year" in site else risk.ground_flash_density(site["thunderstorm_days"])["ng_per_km2_year"]
        area = risk.collection_area(s["length_m"], s["width_m"], s["height_m"])
        events = risk.dangerous_events(ng, area["collection_area_m2"], s["location"])
    except KeyError as exc:
        raise LightningError("err_document", detail=f"`{exc.args[0]}` is missing") from exc
    out = {"ng_per_km2_year": ng, "collection_area": area, "events": events}
    comps = (spec.get("risk") or {}).get("components")
    if comps:
        out["risk"] = risk.risk_components(events["nd_per_year"], comps)
    return out


def _protection(spec: Dict[str, Any]) -> Dict[str, Any]:
    level = spec.get("protection_level")
    if level is None:
        return {}
    sphere = risk.rolling_sphere(level)
    rods = spec.get("rods")
    out = {"level": sphere}
    if rods:
        try:
            out["rod"] = risk.rod_protection_radius(rods["rod_height_m"], rods["point_height_m"], sphere["rolling_sphere_m"])
        except KeyError as exc:
            raise LightningError("err_document", detail=f"`rods.{exc.args[0]}` is missing") from exc
    return out


def _earthing(spec: Dict[str, Any]) -> Dict[str, Any]:
    e = spec.get("earthing")
    if not e:
        return {}
    try:
        limits = earth.tolerable_voltages(e["fault_clearing_time_s"], e["surface_resistivity_ohm_m"], surface_layer_factor_cs=e.get("surface_layer_factor_cs", 1.0), body_weight_kg=str(e.get("body_weight_kg", "50")))
        out = {"limits": limits, "gpr": earth.ground_potential_rise(e["fault_current_a"], e["earthing_resistance_ohm"], touch_limit_v=limits["touch_v"])}
        if "single_electrode_resistance_ohm" in e:
            out["electrodes"] = earth.electrodes_needed(e["single_electrode_resistance_ohm"], e["target_ohm"], e["utilisation_factor"])
    except KeyError as exc:
        raise LightningError("err_document", detail=f"`earthing.{exc.args[0]}` is missing") from exc
    return out


def _warnings() -> List[Dict[str, str]]:
    """The warnings of the document in both languages."""
    return [text("warn_terminals"), text("warn_screening"), text("warn_surge")]


def lightning_memorandum(spec: Dict[str, Any]) -> Dict[str, Any]:
    """The lightning and earthing memorandum of the structure `spec` (see `examples/lightning_structure.json`): {document, label, status, inputs, results, summary, assumptions, warnings, sources, not_obtained}."""
    if not isinstance(spec, dict):
        raise LightningError("err_document", detail="the input must be an object")
    exposure = _exposure(spec)
    results = {"exposure": exposure, "protection": _protection(spec), "earthing": _earthing(spec)}
    gpr = results["earthing"].get("gpr")
    summary = {"protection_needed": (exposure.get("risk") or {}).get("protection_needed"), "earthing_screening_ok": None if gpr is None else gpr["screening_ok"],
               "electrodes": (results["earthing"].get("electrodes") or {}).get("electrodes")}
    return tag({"document": "lightning_memorandum", "title": {"en": "Lightning and earthing memorandum", "es": "Memoria de rayos y puesta a tierra"}, "project": spec.get("project"), "inputs": copy.deepcopy(spec),
                "results": results, "summary": summary, "assumptions": [text("unverified")], "warnings": [w["en"] for w in _warnings()], "sources": list(SOURCES),
                "warnings_i18n": _warnings(), "sources_i18n": [text(code) for code in SOURCE_CODES],
                "not_obtained": [{"id": k, "en": v["en"], "es": v["es"]} for k, v in reference()["not_obtained"].items()]})
