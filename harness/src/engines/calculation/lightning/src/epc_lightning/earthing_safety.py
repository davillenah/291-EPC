"""Touch and step voltage limits and the earthing of an elevated metallic structure (research-derived, pending verification).

IEEE Std 80 forms: tolerable body current I_B = k / sqrt(t_s) (k = 0.116 for 50 kg, 0.157 for 70 kg, 0.03 s to 3 s), E_touch = (R_B + 1.5 Cs rho_s) I_B, E_step = (R_B + 6 Cs rho_s) I_B, R_B = 1000 ohm.
`ground_potential_rise` is I R; `electrodes_needed` is the number of identical electrodes in parallel that brings the earthing under a target for a utilisation factor the client gives. The surface-layer
factor Cs, the electrode resistance and the utilisation factor are INPUTS (the grounding engine holds the rod formula). Pure functions.
"""
import math
from typing import Any, Dict

from epc_lightning.errors import LightningError
from epc_lightning.reference import choice, number, reference, tag


def tolerable_voltages(fault_clearing_time_s: float, surface_resistivity_ohm_m: float, *, surface_layer_factor_cs: float = 1.0, body_weight_kg: str = "50") -> Dict[str, Any]:
    """{touch_v, step_v, body_current_a}: the tolerable voltages for a fault cleared in `fault_clearing_time_s` (0.03 to 3 s) on a surface of resistivity `surface_resistivity_ohm_m`. `surface_layer_factor_cs` 1.0 means no surface layer."""
    ref = reference()["touch_step"]
    t, rho = number(fault_clearing_time_s, "fault_clearing_time_s", positive=True), number(surface_resistivity_ohm_m, "surface_resistivity_ohm_m", positive=True)
    cs = number(surface_layer_factor_cs, "surface_layer_factor_cs", positive=True)
    if not 0.03 <= t <= 3.0:
        raise LightningError("err_number", field="fault_clearing_time_s", rule="from 0.03 to 3", value=t)
    k = ref["body_current_coefficient"][choice(body_weight_kg, "body_weight_kg", ref["body_current_coefficient"])]
    ib = k / math.sqrt(t)
    rb = ref["body_resistance_ohm"]
    return tag({"body_current_a": round(ib, 5), "touch_v": round((rb + ref["touch_factor"] * cs * rho) * ib, 2), "step_v": round((rb + ref["step_factor"] * cs * rho) * ib, 2), "body_weight_kg": body_weight_kg,
                "body_current_coefficient": k, "fault_clearing_time_s": t, "surface_resistivity_ohm_m": rho, "surface_layer_factor_cs": cs, "body_resistance_ohm": rb, "touch_factor": ref["touch_factor"], "step_factor": ref["step_factor"]})


def ground_potential_rise(fault_current_a: float, earthing_resistance_ohm: float, *, touch_limit_v: float) -> Dict[str, Any]:
    """GPR = I R and the first screening against the tolerable touch voltage (a GPR below it needs no further study; above it the touch and step voltages of the real layout must be calculated)."""
    i, r, limit = number(fault_current_a, "fault_current_a", positive=True), number(earthing_resistance_ohm, "earthing_resistance_ohm", positive=True), number(touch_limit_v, "touch_limit_v", positive=True)
    gpr = i * r
    return tag({"gpr_v": round(gpr, 2), "touch_limit_v": limit, "screening_ok": gpr <= limit, "further_study_needed": gpr > limit, "fault_current_a": i, "earthing_resistance_ohm": r})


def electrodes_needed(single_electrode_resistance_ohm: float, target_ohm: float, utilisation_factor: float) -> Dict[str, Any]:
    """The number n of identical electrodes in parallel with the utilisation factor eta (0 to 1] that reaches the target: R = R1 / (n eta)."""
    r1, target, eta = number(single_electrode_resistance_ohm, "single_electrode_resistance_ohm", positive=True), number(target_ohm, "target_ohm", positive=True), number(utilisation_factor, "utilisation_factor", positive=True)
    if eta > 1.0:
        raise LightningError("err_number", field="utilisation_factor", rule="up to 1", value=eta)
    n = max(int(math.ceil(r1 / (eta * target))), 1)
    return tag({"electrodes": n, "resistance_ohm": round(r1 / (n * eta), 4), "target_ohm": target, "single_electrode_resistance_ohm": r1, "utilisation_factor": eta})
