"""Stability of a structure under wind: sliding, overturning, uplift and the ballast they ask for (research-derived, pending verification).

Plain statics on a two-support-line model seen across the wind: the leeward support line is the overturning edge, `base_width_m` is the distance to the windward line, the weight acts at `weight_lever_m` from the
leeward edge, the horizontal wind force at `wind_height_m` above the base and the vertical (uplift) force at `uplift_lever_m` from the leeward edge. Partial factors and the friction coefficient are INPUTS (the research
found no authoritative values; `reference.stability` lists the values seen). Sign: forces are magnitudes; only the uplift (suction) case is unfavourable for stability, the pressure case adds weight and is not credited.
"""
import math
from typing import Any, Dict

from epc_structures.errors import StructuresError
from epc_structures.reference import G, number, tag


def _inputs(weight_n, horizontal_n, uplift_n, wind_height_m, base_width_m, weight_lever_m, uplift_lever_m, friction, gamma_g, gamma_w, supports_per_line):
    v = {"weight_n": number(weight_n, "weight_n", non_negative=True), "horizontal_n": number(horizontal_n, "horizontal_n", non_negative=True), "uplift_n": number(uplift_n, "uplift_n", non_negative=True),
         "wind_height_m": number(wind_height_m, "wind_height_m", positive=True), "base_width_m": number(base_width_m, "base_width_m", positive=True),
         "weight_lever_m": number(weight_lever_m, "weight_lever_m", non_negative=True), "uplift_lever_m": number(uplift_lever_m, "uplift_lever_m", non_negative=True),
         "friction": number(friction, "friction", positive=True), "gamma_g": number(gamma_g, "gamma_g", positive=True), "gamma_w": number(gamma_w, "gamma_w", positive=True)}
    if not isinstance(supports_per_line, int) or isinstance(supports_per_line, bool) or supports_per_line < 1:
        raise StructuresError("err_number", field="supports_per_line", rule="a whole number from 1", value=supports_per_line)
    for k in ("weight_lever_m", "uplift_lever_m"):
        if v[k] > v["base_width_m"]:
            raise StructuresError("err_number", field=k, rule=f"not above the base width {v['base_width_m']:g} m", value=v[k])
    v["supports_per_line"] = supports_per_line
    return v


def _extra_weight(v: Dict[str, float], lever_m: float) -> Dict[str, float]:
    """The extra permanent weight (N) each check asks for, with the extra weight acting at `lever_m` from the leeward edge."""
    gg, gw = v["gamma_g"], v["gamma_w"]
    uplift = (gw * v["uplift_n"] - gg * v["weight_n"]) / gg
    sliding = (gw * v["horizontal_n"] / v["friction"] + gw * v["uplift_n"]) / gg - v["weight_n"]
    m_over = gw * (v["horizontal_n"] * v["wind_height_m"] + v["uplift_n"] * v["uplift_lever_m"])
    overturning = (m_over / gg - v["weight_n"] * v["weight_lever_m"]) / lever_m
    return {"uplift": max(uplift, 0.0), "sliding": max(sliding, 0.0), "overturning": max(overturning, 0.0)}


def _ballast_lever(v: Dict[str, float], ballast_lever_m: float = None) -> float:
    """The lever arm of the ballast: the one given, or the weight lever."""
    lever = v["weight_lever_m"] if ballast_lever_m is None else number(ballast_lever_m, "ballast_lever_m", positive=True)
    if lever <= 0:
        raise StructuresError("err_number", field="ballast_lever_m", rule="above 0 (the ballast needs a lever arm; give `ballast_lever_m` when the weight acts on the leeward edge)", value=lever)
    return lever


def _utilisation(demand: float, capacity: float):
    """Demand over capacity; None when there is demand and no capacity at all (JSON has no infinity)."""
    return 0.0 if demand <= 0 else (None if capacity <= 0 else demand / capacity)


def _checks(v: Dict[str, float], slide_demand: float, slide_resist: float, m_over: float, m_stab: float) -> Dict[str, Dict[str, Any]]:
    gg, gw = v["gamma_g"], v["gamma_w"]
    checks = {"sliding": {"demand_n": round(slide_demand, 2), "capacity_n": round(slide_resist, 2), "utilisation": _utilisation(slide_demand, slide_resist)},
              "overturning": {"demand_nm": round(m_over, 2), "capacity_nm": round(m_stab, 2), "utilisation": _utilisation(m_over, m_stab)},
              "uplift": {"demand_n": round(gw * v["uplift_n"], 2), "capacity_n": round(gg * v["weight_n"], 2), "utilisation": _utilisation(gw * v["uplift_n"], gg * v["weight_n"])}}
    for c in checks.values():
        c["ok"] = c["utilisation"] is not None and c["utilisation"] <= 1.0
        c["utilisation"] = None if c["utilisation"] is None else round(c["utilisation"], 4)
    return checks


def stability(weight_n: float, horizontal_n: float, uplift_n: float, *, wind_height_m: float, base_width_m: float, weight_lever_m: float, uplift_lever_m: float, friction: float,
              gamma_g: float, gamma_w: float, supports_per_line: int = 1, ballast_lever_m: float = None) -> Dict[str, Any]:
    """{sliding, overturning, uplift: {utilisation, ok, ...}, required_ballast_kg, governing, windward_line_tension_n, per_support_tension_n}.

    Utilisation is demand over capacity (ok when at most 1). `required_ballast_kg` is the extra mass, acting at `ballast_lever_m` (default the weight lever), that makes all three checks pass.
    """
    v = _inputs(weight_n, horizontal_n, uplift_n, wind_height_m, base_width_m, weight_lever_m, uplift_lever_m, friction, gamma_g, gamma_w, supports_per_line)
    gg, gw = v["gamma_g"], v["gamma_w"]
    lever = _ballast_lever(v, ballast_lever_m)
    slide_resist = max(v["friction"] * (gg * v["weight_n"] - gw * v["uplift_n"]), 0.0)
    slide_demand = gw * v["horizontal_n"]
    m_over = gw * (v["horizontal_n"] * v["wind_height_m"] + v["uplift_n"] * v["uplift_lever_m"])
    m_stab = gg * v["weight_n"] * v["weight_lever_m"]
    net_up = gw * v["uplift_n"] - gg * v["weight_n"]
    checks = _checks(v, slide_demand, slide_resist, m_over, m_stab)
    extra = _extra_weight(v, lever)
    governing = max(extra, key=extra.get) if any(extra.values()) else None
    # the windward line takes the couple not covered by the weight; the leeward line carries the rest (a two-line model: only the windward tension is a design value here)
    windward = max((m_over - m_stab) / v["base_width_m"], 0.0)
    return tag({"checks": checks, "required_ballast_kg": round(max(extra.values()) / G, 2), "extra_weight_by_check_n": {k: round(x, 2) for k, x in extra.items()}, "governing": governing,
                "net_uplift_n": round(max(net_up, 0.0), 2), "per_support_shear_n": round(gw * v["horizontal_n"] / (2.0 * v["supports_per_line"]), 2), "windward_line_tension_n": round(windward, 2), "per_support_tension_n": round(windward / v["supports_per_line"], 2),
                "inputs": {k: v[k] for k in ("gamma_g", "gamma_w", "friction")}})
