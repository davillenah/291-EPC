"""The coverage rule of a detector type under a standard (research-derived, pending verification): the horizontal radius and, when the standard gives it, the area one detector may cover.

The values are data (`data/fire_detection_reference.json`): NFPA 72 smoke from the nominal spacing and the 0.7 factor (radius = 0.7 x spacing, area = spacing^2), BS 5839-1 smoke and heat by radius (the area is the square inscribed in the radius).
A combination the research could not obtain (NFPA 72 heat, EN 54-14, special ceilings) is refused with its reason: the client gives the radius and area of the detector's listing as an override. Pure functions.
"""
from typing import Any, Dict, Optional

from epc_fire_detection.errors import FireDetectionError
from epc_fire_detection.reference import choice, number, reference, tag

STANDARDS = ("nfpa72", "bs5839_1")


def coverage_rule(standard: str, detector: str, ceiling_height_m: Optional[float] = None, *, override: Optional[Dict[str, float]] = None, heat_class: str = "other") -> Dict[str, Any]:
    """{standard, detector, radius_m, area_m2 (None when only a radius is known), source: reference|override, max_ceiling_height_m, height_ok}.

    `override` {radius_m, area_m2?} replaces the reference (the data of the detector's listing or of the standard the client holds). `heat_class` ("A1" or "other") picks the BS 5839-1 height limit of a heat detector.
    """
    choice(standard, "standard", STANDARDS)
    choice(detector, "detector", ("smoke", "heat"))
    height = None if ceiling_height_m is None else number(ceiling_height_m, "ceiling_height_m", positive=True)
    if override:
        radius = number(override.get("radius_m"), "override.radius_m", positive=True)
        area = None if override.get("area_m2") is None else number(override["area_m2"], "override.area_m2", positive=True)
        return tag({"standard": standard, "detector": detector, "radius_m": radius, "area_m2": area, "source": "override", "max_ceiling_height_m": None, "height_ok": None})
    entry = reference()["coverage"].get(standard, {}).get(detector)
    if entry is None:
        raise FireDetectionError("err_document", detail=f"no coverage value was obtained for {detector} detectors under {standard}: give `coverage` {{radius_m, area_m2}} from the detector listing or the standard")
    if "spacing_m" in entry:
        radius, area = round(entry["max_distance_factor"] * entry["spacing_m"], 4), round(entry["spacing_m"] ** 2, 4)
    else:
        radius, area = entry["radius_m"], None
    limits = entry.get("max_ceiling_height_m")
    limit = None if limits is None else limits[choice(heat_class, "heat_class", limits)]
    return tag({"standard": standard, "detector": detector, "radius_m": radius, "area_m2": area, "source": "reference", "max_ceiling_height_m": limit, "height_ok": None if limit is None or height is None else height <= limit})
