"""Shading of the roof modules by obstacles (PV-14): the share of the direct beam each module loses to the shadow of a chimney, tank or skylight.

Method (geometry from first principles, no norm value): an obstacle is a vertical prism of height `height_m` over a rectangle of the roof plane. For one sun position its shadow on the plane
is the convex hull of its base and of its top projected along the sun ray onto the plane. The shaded share of a module is the area of that hull inside the module rectangle. The energy lost is
weighted by the direct beam on the plane (cos of the angle of incidence times a clear-sky air-mass attenuation, Meinel and Meinel: 0.7 ** AM**0.678), for the 21st of each month and every
`STEP_MIN` minutes with the sun above `MIN_ELEVATION_DEG`.

Research-Derived, Pending Verification: the clear-sky weighting and the sampling are assumptions of this module (see `docs/governance/RESEARCH_PV_SHADING.md`). Only the direct beam is shaded; the sky
diffuse light is not reduced, so the loss is a lower bound of the real one. An obstacle without `height_m` is not evaluated (the DXF carries no height): it is listed, never defaulted.
The function is pure: all data are arguments, the same input gives the same answer.
"""
import math
from datetime import date
from typing import Any, Dict, List, Sequence, Tuple

from epc_pv import solar
from epc_pv.messages import text
from epc_pv.model import PvError

LABEL, STATUS = "Research-Derived, Pending Verification", "pending review"
STEP_MIN = 30
MIN_ELEVATION_DEG = 5.0
SAMPLE_DAYS = tuple(date(2021, m, 21) for m in range(1, 13))
Point = Tuple[float, float]


def _hull(points: Sequence[Point]) -> List[Point]:
    pts = sorted(set(points))
    if len(pts) < 3:
        return pts

    def half(seq):
        out: List[Point] = []
        for p in seq:
            while len(out) >= 2 and (out[-1][0] - out[-2][0]) * (p[1] - out[-2][1]) - (out[-1][1] - out[-2][1]) * (p[0] - out[-2][0]) <= 0:
                out.pop()
            out.append(p)
        return out[:-1]
    return half(pts) + half(reversed(pts))


def _clip(subject: List[Point], clip: List[Point]) -> List[Point]:
    """Sutherland-Hodgman: the part of `subject` inside the convex counter-clockwise polygon `clip`."""
    out = subject
    for i in range(len(clip)):
        a, b = clip[i], clip[(i + 1) % len(clip)]
        inside = lambda p: (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0]) >= 0
        src, out = out, []
        for j in range(len(src)):
            p, q = src[j], src[(j + 1) % len(src)]
            if inside(p) != inside(q):
                d1, d2 = (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0]), (b[0] - a[0]) * (q[1] - a[1]) - (b[1] - a[1]) * (q[0] - a[0])
                t = d1 / (d1 - d2)
                out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
            if inside(q):
                out.append(q)
        if not out:
            return []
    return out


def _area(poly: List[Point]) -> float:
    return abs(sum(poly[i][0] * poly[(i + 1) % len(poly)][1] - poly[(i + 1) % len(poly)][0] * poly[i][1] for i in range(len(poly)))) / 2.0 if len(poly) >= 3 else 0.0


def _number(value: Any, field: str, positive: bool = True) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or (value <= 0 if positive else False):
        raise PvError("err_shading_input", field=field)
    return float(value)


def _frame(tilt_deg: float, azimuth_deg: float):
    """Unit vectors (east, north, up) of: the eave direction x, the up-slope direction y and the plane normal. Azimuth from north, clockwise, of the face normal."""
    b, a = math.radians(tilt_deg), math.radians(azimuth_deg)
    ex = (math.cos(a), -math.sin(a), 0.0)                       # along the eave, to the right of a person facing the roof
    up_h = (-math.sin(a), -math.cos(a), 0.0)                    # horizontal direction up the slope
    ey = (up_h[0] * math.cos(b), up_h[1] * math.cos(b), math.sin(b))
    normal = (math.sin(a) * math.sin(b), math.cos(a) * math.sin(b), math.cos(b))
    return ex, ey, normal


def _dot(u: Sequence[float], v: Sequence[float]) -> float:
    return u[0] * v[0] + u[1] * v[1] + u[2] * v[2]


def _shadow(obstacle: Dict[str, float], sun: Sequence[float], ex, ey, normal) -> List[Point]:
    """Shadow polygon (plane coordinates) of one obstacle for the sun direction `sun` (unit vector to the sun), or [] when the sun is behind the plane."""
    sn = _dot(sun, normal)
    if sn <= 1e-6:
        return []
    x0, y0, w, d, h = obstacle["x"], obstacle["y"], obstacle["width_m"], obstacle["depth_m"], obstacle["height_m"]
    base = [(x0, y0), (x0 + w, y0), (x0 + w, y0 + d), (x0, y0 + d)]
    pts = list(base)
    for bx, by in base:
        # top point = base point + h vertical; the ray to the sun through it meets the plane `t` before: P = Q - (dist / sn) * sun
        qx, qy, qz = (bx * ex[0] + by * ey[0], bx * ex[1] + by * ey[1], bx * ex[2] + by * ey[2] + h)
        dist = qx * normal[0] + qy * normal[1] + qz * normal[2]
        px, py, pz = qx - dist / sn * sun[0], qy - dist / sn * sun[1], qz - dist / sn * sun[2]
        pts.append((px * ex[0] + py * ex[1] + pz * ex[2], px * ey[0] + py * ey[1] + pz * ey[2]))
    return _hull(pts)


def _suns(latitude_deg: float, longitude_deg: float):
    """(unit vector to the sun, weight) for every sample with the sun up; the weight is the clear-sky direct beam (Meinel) before the angle of incidence."""
    for day in SAMPLE_DAYS:
        for minute in range(0, 1440, STEP_MIN):
            zen, _app, az = solar.position(day, float(minute), latitude_deg, longitude_deg)
            if 90.0 - zen < MIN_ELEVATION_DEG:
                continue
            z, a = math.radians(zen), math.radians(az)
            air_mass = 1.0 / max(math.cos(z), 0.05)
            beam = solar.extra_radiation_w_m2(day.timetuple().tm_yday) * 0.7 ** (air_mass ** 0.678)
            yield (math.sin(z) * math.sin(a), math.sin(z) * math.cos(a), math.cos(z)), beam


def _plane_numbers(plane: Dict[str, Any], latitude_deg: float, longitude_deg: float):
    """(tilt, azimuth, module width, module depth): the validated numbers of a plane, checked in the same order as always."""
    tilt, azimuth = _number(plane.get("tilt_deg"), "tilt_deg", False), _number(plane.get("azimuth_deg"), "azimuth_deg", False)
    size = plane.get("module") or {}
    mw, md = _number(size.get("width_m"), "module.width_m"), _number(size.get("depth_m"), "module.depth_m")
    _number(latitude_deg, "latitude_deg", False)
    _number(longitude_deg, "longitude_deg", False)
    return tilt, azimuth, mw, md


def _heighted_obstacles(plane: Dict[str, Any]):
    """(obstacles with a height, the labels of those without one)."""
    evaluated: List[Dict[str, float]] = []
    skipped: List[str] = []
    for i, ob in enumerate(plane.get("obstacles", [])):
        if ob.get("height_m") is None:
            skipped.append(f"{plane.get('id', '?')}.obstacles[{i}]")
            continue
        evaluated.append({"x": float(ob["x"]), "y": float(ob["y"]), "width_m": float(ob["width_m"]), "depth_m": float(ob["depth_m"]), "height_m": _number(ob["height_m"], f"obstacles[{i}].height_m")})
    return evaluated, skipped


def _beam_losses(cells, mw, md, evaluated, frame, latitude_deg, longitude_deg):
    """(lost, total): the energy-weighted beam lost and received by every module over the sample days."""
    ex, ey, normal = frame
    lost = [0.0] * len(cells)
    total = [0.0] * len(cells)
    if not (evaluated and cells):
        return lost, total
    for sun, beam in _suns(latitude_deg, longitude_deg):
        cos_in = _dot(sun, normal)
        if cos_in <= 0.0:
            continue
        weight = beam * cos_in
        shadows = [s for s in (_shadow(o, sun, ex, ey, normal) for o in evaluated) if len(s) >= 3]
        for k, c in enumerate(cells):
            total[k] += weight
            rect = [(c["x"], c["y"]), (c["x"] + mw, c["y"]), (c["x"] + mw, c["y"] + md), (c["x"], c["y"] + md)]
            share = min(1.0, sum(_area(_clip(rect, s)) for s in shadows) / (mw * md))
            lost[k] += weight * share
    return lost, total


def obstacle_shading(plane: Dict[str, Any], latitude_deg: float, longitude_deg: float) -> Dict[str, Any]:
    """Shading of the modules of one planned roof plane (an element of `plan_roof()["planes"]`, its obstacles with `height_m`).

    Returns {plane, beam_loss_pct (energy-weighted over the modules, direct beam only), modules: [{x, y, loss_pct}], evaluated, not_evaluated (obstacles without a height), warnings, label, status}.
    """
    tilt, azimuth, mw, md = _plane_numbers(plane, latitude_deg, longitude_deg)
    evaluated, skipped = _heighted_obstacles(plane)
    cells = plane.get("cells", [])
    lost, total = _beam_losses(cells, mw, md, evaluated, _frame(tilt, azimuth), latitude_deg, longitude_deg)
    modules = [{"x": c["x"], "y": c["y"], "loss_pct": round(100.0 * lost[k] / total[k], 3) if total[k] else 0.0} for k, c in enumerate(cells)]
    all_total = sum(total)
    warnings = [{"code": "shading_obstacle_height", **text("shading_obstacle_height", obstacles=", ".join(skipped))}] if skipped else []
    return {"plane": plane.get("id"), "beam_loss_pct": round(100.0 * sum(lost) / all_total, 3) if all_total else 0.0, "modules": modules, "evaluated": len(evaluated), "not_evaluated": skipped, "warnings": warnings,
            "diffuse_not_shaded": True, "label": LABEL, "status": STATUS}
