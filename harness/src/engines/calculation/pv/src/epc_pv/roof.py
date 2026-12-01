"""Roof layout: where the modules go on each roof plane, and the arrays that follow from it.

A roof is a list of planes. Each plane is a rectangle in its own coordinates (metres): `x` along the eave, `y` up the slope, origin at the lower-left corner, with its tilt and azimuth (from north,
clockwise; in the southern hemisphere the sunny side is 0). The modules lie on the plane (same tilt and azimuth), so no row spacing is needed. Obstacles (chimneys, tanks, skylights) are rectangles
on the plane; a margin (`setback_m`) is kept free along every edge. Modules are placed on a grid in portrait or landscape, the one that holds more; cells touching an obstacle are dropped.

  plan(roof)       placement of every plane + the arrays for `epc_pv.run` (one array per plane: orientations are never mixed on one MPPT)
  `target_modules`  when given, only that many modules are placed (row by row from the eave); the result says if the roof is too small

Several planes are several arrays (one orientation per array, so one MPPT never mixes orientations). The planes can come from a DXF of the roof (`epc_pv.roofdxf`).
Wind uplift and ballast are NOT calculated (no wind value in the norm register): every result says so in a `roof_wind_pending` warning.
Every datum is given (module size, gap, planes): nothing is defaulted here. Flat roofs with tilted frames and sloped shading between obstacles and modules are not covered (see the README).
"""
from typing import Any, Dict, List, Optional, Tuple

from epc_pv.layout import ORIENTATIONS, _need, _number
from epc_pv.messages import bi, item
from epc_pv.model import PvError

SCHEMA_VERSION = "1.0"
PLANE_KEYS = ("id", "width_m", "slope_m", "tilt_deg", "azimuth_deg", "setback_m")
OBSTACLE_KEYS = ("x", "y", "width_m", "depth_m")


def _check_module(roof: Dict[str, Any]) -> None:
    dims = roof["module_dimensions_mm"]
    if not (isinstance(dims, list) and len(dims) == 2 and all(isinstance(d, (int, float)) and not isinstance(d, bool) and d > 0 for d in dims)):
        raise PvError("err_type", name="roof.module_dimensions_mm", kind=bi("[long side, short side] in mm", "[lado largo, lado corto] en mm"))
    _number(roof, "module_gap_m", "roof", positive=False)
    _need(roof["array"], ("module", "inverter"), "roof.array")


def _check_plane(plane: Dict[str, Any], where: str) -> None:
    _need(plane, PLANE_KEYS, where)
    for key in ("width_m", "slope_m"):
        _number(plane, key, where)
    _number(plane, "setback_m", where, positive=False)
    for key, hi in (("tilt_deg", 90), ("azimuth_deg", 360)):
        if isinstance(plane[key], bool) or not isinstance(plane[key], (int, float)) or not 0 <= plane[key] <= hi:
            raise PvError("err_range", name=f"{where}.{key}", rule=f"0 to {hi}", value=plane[key])
    if plane.get("outline") is not None:
        _check_outline(plane["outline"], f"{where}.outline")
    for j, ob in enumerate(plane.get("obstacles", [])):
        _need(ob, OBSTACLE_KEYS, f"{where}.obstacles[{j}]")
        for key in OBSTACLE_KEYS:
            _number(ob, key, f"{where}.obstacles[{j}]", positive=key in ("width_m", "depth_m"))


def check(roof: Any) -> None:
    """Refuse an incomplete or wrong roof input, in English and Spanish."""
    _need(roof, ("planes", "module_dimensions_mm", "module_gap_m", "array"), "roof")
    if not isinstance(roof["planes"], list) or not roof["planes"]:
        raise PvError("err_type", name="roof.planes", kind=bi("a non-empty list", "una lista no vacía"))
    _check_module(roof)
    for k, plane in enumerate(roof["planes"]):
        _check_plane(plane, f"roof.planes[{k}]")
    target = roof.get("target_modules")
    if target is not None and (isinstance(target, bool) or not isinstance(target, int) or target < 1):
        raise PvError("err_range", name="roof.target_modules", rule=">=1 (integer)", value=target)


def _check_outline(outline: Any, where: str) -> None:
    """An outline is a list of at least three [x, y] points (metres, plane coordinates); the plane is not a rectangle (PV-27)."""
    ok = isinstance(outline, list) and len(outline) >= 3 and all(isinstance(p, (list, tuple)) and len(p) == 2 and all(isinstance(c, (int, float)) and not isinstance(c, bool) for c in p) for p in outline)
    if not ok:
        raise PvError("err_type", name=where, kind=bi("a list of at least three [x, y] points in metres", "una lista de al menos tres puntos [x, y] en metros"))


def _on_polygon_side(p: Tuple[float, float], a: Tuple[float, float], b: Tuple[float, float]) -> float:
    return (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])


def _point_in(p: Tuple[float, float], poly: List[Tuple[float, float]]) -> bool:
    """Ray casting; a point on the border counts as inside."""
    x, y, inside = p[0], p[1], False
    for i in range(len(poly)):
        a, b = poly[i], poly[(i + 1) % len(poly)]
        if abs(_on_polygon_side(p, a, b)) < 1e-9 and min(a[0], b[0]) - 1e-9 <= x <= max(a[0], b[0]) + 1e-9 and min(a[1], b[1]) - 1e-9 <= y <= max(a[1], b[1]) + 1e-9:
            return True
        if (a[1] > y) != (b[1] > y) and x < (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1]) + a[0]:
            inside = not inside
    return inside


def _cross(a, b, c, d) -> bool:
    """The segments ab and cd cross properly (they share no end point and each separates the other's ends)."""
    d1, d2, d3, d4 = _on_polygon_side(c, a, b), _on_polygon_side(d, a, b), _on_polygon_side(a, c, d), _on_polygon_side(b, c, d)
    return d1 * d2 < -1e-12 and d3 * d4 < -1e-12


def _rect_in_polygon(x0: float, y0: float, x1: float, y1: float, poly: List[Tuple[float, float]]) -> bool:
    """The rectangle lies inside the polygon (the border counts as inside): its corners and centre are inside, no polygon edge crosses a rectangle edge and no vertex lies strictly inside the rectangle."""
    corners = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    if not all(_point_in(c, poly) for c in corners + [((x0 + x1) / 2.0, (y0 + y1) / 2.0)]):
        return False
    if any(x0 + 1e-9 < v[0] < x1 - 1e-9 and y0 + 1e-9 < v[1] < y1 - 1e-9 for v in poly):
        return False
    edges = [(poly[i], poly[(i + 1) % len(poly)]) for i in range(len(poly))]
    return not any(_cross(corners[k], corners[(k + 1) % 4], a, b) for k in range(4) for a, b in edges)


def _hits(cell: Tuple[float, float, float, float], obstacles: List[Dict[str, Any]]) -> bool:
    x, y, w, d = cell
    return any(x < o["x"] + o["width_m"] and o["x"] < x + w and y < o["y"] + o["depth_m"] and o["y"] < y + d for o in obstacles)


def _grid(plane: Dict[str, Any], along: float, across: float, gap: float) -> List[Dict[str, float]]:
    """Free cells of the plane for a module `along` the eave and `across` up the slope, row by row from the eave."""
    s = float(plane["setback_m"])
    usable_w, usable_l = float(plane["width_m"]) - 2 * s, float(plane["slope_m"]) - 2 * s
    cols, rows = int((usable_w + gap) // (along + gap)), int((usable_l + gap) // (across + gap))
    obstacles = plane.get("obstacles", [])
    outline = [(float(p[0]), float(p[1])) for p in plane["outline"]] if plane.get("outline") else None
    cells = []
    for r in range(max(rows, 0)):
        for c in range(max(cols, 0)):
            cell = (s + c * (along + gap), s + r * (across + gap), along, across)
            if not _hits(cell, obstacles) and (outline is None or _rect_in_polygon(cell[0] - s, cell[1] - s, cell[0] + cell[2] + s, cell[1] + cell[3] + s, outline)):
                cells.append({"x": round(cell[0], 3), "y": round(cell[1], 3), "row": r + 1})
    return cells


def _best(plane: Dict[str, Any], long_m: float, short_m: float, gap: float) -> Tuple[str, List[Dict[str, float]], Dict[str, float]]:
    """(orientation, cells, module size on the plane) of the orientation that holds more modules (portrait on a tie)."""
    options = {"portrait": (short_m, long_m), "landscape": (long_m, short_m)}
    best = max(ORIENTATIONS, key=lambda o: (len(_grid(plane, *options[o], gap)), o == "portrait"))
    along, across = options[best]
    return best, _grid(plane, along, across, gap), {"width_m": along, "depth_m": across}


def _plane(plane: Dict[str, Any], roof: Dict[str, Any], wanted: Optional[int]) -> Dict[str, Any]:
    long_m, short_m = (d / 1000.0 for d in roof["module_dimensions_mm"])
    orientation, cells, size = _best(plane, long_m, short_m, float(roof["module_gap_m"]))
    capacity = len(cells)
    placed = cells if wanted is None else cells[:max(wanted, 0)]
    return {"id": plane["id"], "width_m": float(plane["width_m"]), "slope_m": float(plane["slope_m"]), "tilt_deg": float(plane["tilt_deg"]), "azimuth_deg": float(plane["azimuth_deg"]),
            "setback_m": float(plane["setback_m"]), "obstacles": [dict(o) for o in plane.get("obstacles", [])], **({"outline": [list(p) for p in plane["outline"]]} if plane.get("outline") else {}), "orientation": orientation, "module": size,
            "capacity": capacity, "modules": len(placed), "cells": [dict(c) for c in placed]}


def _arrays(planes: List[Dict[str, Any]], template: Dict[str, Any]) -> List[Dict[str, Any]]:
    """One array per plane that holds modules: the template (module, inverter, ratio or inverter count) with the plane's tilt, azimuth and module count."""
    return [dict(template, id=p["id"], name=p["id"], tilt_deg=p["tilt_deg"], azimuth_deg=p["azimuth_deg"], n_modules=p["modules"]) for p in planes if p["modules"] > 0]


def plan(roof: Dict[str, Any]) -> Dict[str, Any]:
    """The roof layout: placement per plane, the arrays for `epc_pv.run` and warnings (a target the roof cannot hold)."""
    check(roof)
    target = roof.get("target_modules")
    planes, left = [], target
    for plane in roof["planes"]:
        done = _plane(plane, roof, left)
        left = None if left is None else left - done["modules"]
        planes.append(done)
    total, capacity = sum(p["modules"] for p in planes), sum(p["capacity"] for p in planes)
    short = (target - total) if target is not None else 0
    return {"schema_version": SCHEMA_VERSION, "planes": planes, "arrays": _arrays(planes, roof["array"]),
            "counts": {"planes": len(planes), "modules": total, "capacity": capacity, "short": short}, "fits": short == 0,
            "warnings": ([item("roof_short", n=short, capacity=capacity)] if short else []) + [item("roof_wind_pending")]}
