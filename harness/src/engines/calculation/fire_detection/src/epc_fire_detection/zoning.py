"""Detection zones: the area of a zone against the limit the standard or the authority gives (research-derived, pending verification).

The research could not confirm the maximum area and the search distance of a zone, so both limits are INPUTS. Pure functions.
"""
from typing import Any, Dict, Iterable

from epc_fire_detection.reference import number, tag


def zone_areas(rooms: Iterable[Dict[str, Any]]) -> Dict[str, float]:
    """The floor area (m2) of each zone from rooms given as {zone, length_m, width_m}."""
    areas: Dict[str, float] = {}
    for r in rooms:
        zone = str(r.get("zone", "Z1"))
        areas[zone] = areas.get(zone, 0.0) + number(r.get("length_m"), "length_m", positive=True) * number(r.get("width_m"), "width_m", positive=True)
    return {k: round(v, 4) for k, v in areas.items()}


def zone_check(areas_m2: Dict[str, float], max_area_m2: float) -> Dict[str, Any]:
    """{zones: {zone: {area_m2, ok}}, ok}: every zone under the limit given."""
    limit = number(max_area_m2, "max_area_m2", positive=True)
    zones = {z: {"area_m2": a, "ok": a <= limit} for z, a in sorted(areas_m2.items())}
    return tag({"max_area_m2": limit, "zones": zones, "ok": all(z["ok"] for z in zones.values())})
