"""Foundations of a column-supported structure: pile pull-out, a short free-head pile under a lateral load, and the base pressure of a footing (research-derived, pending verification).

Closed forms of textbook statics and soil mechanics; the soil data (skin friction, unit weight, friction angle, allowable pressure) and the safety factor are INPUTS: the research found no authoritative value
(`reference.not_obtained`). `pile_pullout`: Q = pi d L f_s + W_pile. `broms_short_cohesionless`: H_u = 0.5 gamma d L^3 K_p / (e + L) with K_p = tan^2(45 + phi / 2) (the author's memory of Broms 1964 for a short
free-head pile in cohesionless soil; valid only when the pile is short and rigid: the function states it). `footing_pressure`: q = V / (B L) (1 +- 6 e / B) and the triangular distribution beyond the middle third.
"""
import math
from typing import Any, Dict

from epc_structures.errors import StructuresError
from epc_structures.reference import number, tag


def _safety(demand_n: float, capacity_n: float, safety_factor: float) -> Dict[str, Any]:
    sf = number(safety_factor, "safety_factor", positive=True)
    allowable = capacity_n / sf
    return {"demand_n": round(demand_n, 2), "allowable_n": round(allowable, 2), "safety_factor": sf, "utilisation": round(demand_n / allowable, 4) if allowable > 0 else None, "ok": demand_n <= allowable}


def pile_pullout(diameter_m: float, length_m: float, skin_friction_pa: float, *, demand_n: float, safety_factor: float, pile_weight_n: float = 0.0) -> Dict[str, Any]:
    """Pull-out of a vertical pile of circular section: capacity Q = pi d L f_s + W_pile against the tension `demand_n` with a safety factor (all given)."""
    d, length = number(diameter_m, "diameter_m", positive=True), number(length_m, "length_m", positive=True)
    fs, w = number(skin_friction_pa, "skin_friction_pa", positive=True), number(pile_weight_n, "pile_weight_n", non_negative=True)
    shaft = math.pi * d * length * fs
    return tag(dict(_safety(number(demand_n, "demand_n", non_negative=True), shaft + w, safety_factor), shaft_capacity_n=round(shaft, 2), pile_weight_n=w))


def broms_short_cohesionless(diameter_m: float, length_m: float, unit_weight_n_m3: float, friction_angle_deg: float, load_height_m: float, *, demand_n: float, safety_factor: float) -> Dict[str, Any]:
    """Ultimate lateral load H_u of a short, rigid, free-head pile in cohesionless soil (load at `load_height_m` above the ground) and its check. Not valid for a long pile: check the pile is short."""
    d, length = number(diameter_m, "diameter_m", positive=True), number(length_m, "length_m", positive=True)
    gamma, e = number(unit_weight_n_m3, "unit_weight_n_m3", positive=True), number(load_height_m, "load_height_m", non_negative=True)
    phi = number(friction_angle_deg, "friction_angle_deg", positive=True)
    if phi >= 60.0:
        raise StructuresError("err_number", field="friction_angle_deg", rule="below 60", value=phi)
    kp = math.tan(math.radians(45.0 + phi / 2.0)) ** 2
    hu = 0.5 * gamma * d * length ** 3 * kp / (e + length)
    out = _safety(number(demand_n, "demand_n", non_negative=True), hu, safety_factor)
    return tag(dict(out, ultimate_lateral_n=round(hu, 2), kp=round(kp, 4), valid_for="a short rigid free-head pile in cohesionless soil only"))


def footing_pressure(vertical_n: float, moment_nm: float, width_m: float, length_m: float, *, allowable_pa: float) -> Dict[str, Any]:
    """Maximum and minimum base pressure of a rectangular footing (`width_m` in the direction of the moment) and the check against the allowable pressure; `contact_ok` is false when the base lifts off beyond half its width."""
    v, m = number(vertical_n, "vertical_n", positive=True), number(moment_nm, "moment_nm", non_negative=True)
    b, length = number(width_m, "width_m", positive=True), number(length_m, "length_m", positive=True)
    allowable = number(allowable_pa, "allowable_pa", positive=True)
    e = m / v
    if e <= b / 6.0:
        qmax, qmin = v / (b * length) * (1.0 + 6.0 * e / b), v / (b * length) * (1.0 - 6.0 * e / b)
    else:
        qmax, qmin = (2.0 * v / (3.0 * length * (b / 2.0 - e)) if e < b / 2.0 else None), 0.0       # None: the resultant is outside the base, no pressure can balance it
    ok = qmax is not None and qmax <= allowable
    return tag({"eccentricity_m": round(e, 4), "q_max_pa": None if qmax is None else round(qmax, 2), "q_min_pa": round(qmin, 2), "allowable_pa": allowable,
                "utilisation": None if qmax is None else round(qmax / allowable, 4), "ok": ok, "full_contact": e <= b / 6.0, "resultant_outside_base": qmax is None})
