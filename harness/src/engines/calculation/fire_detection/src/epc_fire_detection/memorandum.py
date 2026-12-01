"""The fire detection and alarm calculation memorandum of a building (research-derived, pending verification): one call runs the chain and returns the document as data.

Chain: coverage rule of each room's detector -> grid layout of the room -> totals by detector type -> zone areas against the limit given -> battery capacity -> notification circuit voltage drops ->
audibility at the farthest listener. Every number comes from the functions of this engine; the standard, the coverage overrides, the durations, the ageing factor, the circuit data, the sound data and the zone limit are
the project's inputs, never defaulted. The document says it is Research-Derived, Pending Verification. Pure.
"""
import copy
from typing import Any, Dict, List

from epc_fire_detection import audibility, coverage, layout, power, zoning
from epc_fire_detection.errors import FireDetectionError
from epc_fire_detection.messages import text
from epc_fire_detection.reference import reference, tag

SOURCES = [
    "Research record docs/governance/RESEARCH_FIRE_DETECTION.md (2026-11-30): two low-effort research passes; no primary standard was read.",
    "NFPA 72 smoke spacing (30 ft, 0.7 factor): trade articles (secondary). BS 5839-1 radii 7.5 m smoke and 5.3 m heat: installer and manufacturer guides of older editions (secondary).",
    "Battery formula C = (I_standby T_standby + I_alarm T_alarm) k: circuit arithmetic; durations, factor and loads are the project's inputs.",
    "Notification circuit drop: dU = I rho 2 L / S against the panel and appliance voltages the project gives (a hospital authority example is in the reference).",
    "Audibility: free-field spherical spreading (6 dB per doubling); the required level is the project's input (NFPA 72 sleeping-area and BS 5839-1 rule-of-thumb values are in the reference).",
]


def _need(spec: Dict[str, Any], key: str) -> Any:
    if key not in spec:
        raise FireDetectionError("err_document", detail=f"`{key}` is missing")
    return spec[key]


def _room(room: Dict[str, Any], standard: str) -> Dict[str, Any]:
    try:
        rule = coverage.coverage_rule(standard, room["detector"], room.get("ceiling_height_m"), override=room.get("coverage"), heat_class=room.get("heat_class", "other"))
        grid = layout.room_grid(room["length_m"], room["width_m"], rule["radius_m"], rule["area_m2"])
    except KeyError as exc:
        raise FireDetectionError("err_document", detail=f"room `{room.get('id', '?')}`: `{exc.args[0]}` is missing") from exc
    return {"id": room.get("id"), "name": room.get("name"), "zone": room.get("zone", "Z1"), "detector": room["detector"], "length_m": room["length_m"], "width_m": room["width_m"], "ceiling_height_m": room.get("ceiling_height_m"),
            "coverage": {k: rule[k] for k in ("radius_m", "area_m2", "source", "max_ceiling_height_m", "height_ok")}, "layout": {k: grid[k] for k in grid if k not in ("label", "status")}}


def _rooms(spec: Dict[str, Any]) -> List[Dict[str, Any]]:
    rooms = _need(spec, "rooms")
    if not isinstance(rooms, list) or not rooms:
        raise FireDetectionError("err_document", detail="`rooms` must be a non-empty list")
    standard = _need(spec, "standard")
    return [_room(r, standard) for r in rooms]


def _totals(rooms: List[Dict[str, Any]]) -> Dict[str, Any]:
    by_type: Dict[str, int] = {}
    for r in rooms:
        by_type[r["detector"]] = by_type.get(r["detector"], 0) + r["layout"]["count"]
    return {"detectors_by_type": by_type, "detectors": sum(by_type.values()), "rooms": len(rooms), "rooms_over_height_limit": [r["id"] for r in rooms if r["coverage"]["height_ok"] is False]}


def _power(spec: Dict[str, Any]) -> Dict[str, Any]:
    p = spec.get("power")
    if not p:
        return {}
    try:
        return power.battery_capacity_ah(p["standby_a"], p["standby_h"], p["alarm_a"], p["alarm_h"], p["ageing_factor"])
    except KeyError as exc:
        raise FireDetectionError("err_document", detail=f"`power.{exc.args[0]}` is missing") from exc


def _notification(spec: Dict[str, Any]) -> Dict[str, Any]:
    n = spec.get("notification")
    if not n:
        return {}
    try:
        panel_v, min_v = n["panel_voltage_v"], n["appliance_min_voltage_v"]
        limit_pct = 100.0 * (panel_v - min_v) / panel_v
        circuits = [dict(power.voltage_drop(c["current_a"], c["length_m"], c["section_mm2"], supply_v=panel_v, max_drop_pct=limit_pct), id=c.get("id")) for c in n["circuits"]]
    except KeyError as exc:
        raise FireDetectionError("err_document", detail=f"`notification.{exc.args[0]}` is missing") from exc
    return {"allowable_drop_v": round(panel_v - min_v, 4), "circuits": circuits, "ok": all(c["ok"] for c in circuits)}


def _audibility(spec: Dict[str, Any]) -> Dict[str, Any]:
    a = spec.get("audibility")
    if not a:
        return {}
    try:
        required = audibility.required_level_db(a["ambient_db"], a["margin_above_ambient_db"], a.get("minimum_db"))
        return audibility.audibility_check(a["level_at_1m_db"], a["farthest_listener_m"], required, a.get("extra_attenuation_db", 0.0))
    except KeyError as exc:
        raise FireDetectionError("err_document", detail=f"`audibility.{exc.args[0]}` is missing") from exc


def _zones(spec: Dict[str, Any], rooms: List[Dict[str, Any]]) -> Dict[str, Any]:
    limit = (spec.get("zones") or {}).get("max_area_m2")
    if limit is None:
        return {}
    return zoning.zone_check(zoning.zone_areas(rooms), limit)


def _warnings(rooms: List[Dict[str, Any]]) -> List[str]:
    out = ["Each room is a flat-ceiling rectangle with no obstructions, beams, partitions or ventilation: corridors, sloped and high ceilings, beam and joist ceilings and the effect of air flow are not modelled.",
           "Detector type and coverage per room follow the standard the project chose; the fire strategy, the risk assessment and the authority's requirements decide the detector types, the zones and the cause-and-effect and are not calculated here.",
           "Addressable loop limits, visual notification (strobes) and manual call point positions are not calculated."]
    if any(r["coverage"]["height_ok"] is False for r in rooms):
        out.append("Some rooms exceed the maximum ceiling height of their detector type: another detector technology is needed there.")
    return out


def fire_detection_memorandum(spec: Dict[str, Any]) -> Dict[str, Any]:
    """The memorandum of the detection system `spec` (see `examples/office_floor.json`): {document, label, status, inputs, results, summary, assumptions, warnings, sources, not_obtained}."""
    if not isinstance(spec, dict):
        raise FireDetectionError("err_document", detail="the input must be an object")
    rooms = _rooms(spec)
    results = {"rooms": rooms, "totals": _totals(rooms), "zones": _zones(spec, rooms), "battery": _power(spec), "notification": _notification(spec), "audibility": _audibility(spec)}
    checks = {"zones": (results["zones"] or {}).get("ok"), "notification": (results["notification"] or {}).get("ok"), "audibility": (results["audibility"] or {}).get("ok"),
              "ceiling_heights": not results["totals"]["rooms_over_height_limit"]}
    given = {k: v for k, v in checks.items() if v is not None}
    summary = {"detectors": results["totals"]["detectors"], "battery_ah": (results["battery"] or {}).get("capacity_ah"), "checks": given, "all_checks_ok": all(given.values())}
    return tag({"document": "fire_detection_memorandum", "title": {"en": "Fire detection calculation memorandum", "es": "Memoria de cálculo de detección de incendios"}, "project": spec.get("project"),
                "inputs": copy.deepcopy(spec), "results": results, "summary": summary, "assumptions": [text("unverified")], "warnings": _warnings(rooms), "sources": list(SOURCES),
                "not_obtained": [{"id": k, "en": v["en"], "es": v["es"]} for k, v in reference()["not_obtained"].items()]})
