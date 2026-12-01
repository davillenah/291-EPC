"""Power calculations of a fire alarm system: battery capacity, voltage drop of a circuit and the supervision of a loop (research-derived, pending verification).

Standard circuit formulas; the standby and alarm durations, the ageing factor, the allowed voltage drop and the loop limits are INPUTS (the standards and the manufacturer give them; the reference data lists the
values found by research). `battery_capacity_ah`: C = (I_standby T_standby + I_alarm T_alarm) k. `voltage_drop`: dU = I rho 2 L / S for the go and return conductors. Pure functions.
"""
from typing import Any, Dict, Optional

from epc_fire_detection.errors import FireDetectionError
from epc_fire_detection.reference import number, tag

COPPER_RESISTIVITY_OHM_MM2_M = 0.0175          # copper near 20 C, a physical constant of the material (the temperature effect is the caller's)


def battery_capacity_ah(standby_a: float, standby_h: float, alarm_a: float, alarm_h: float, ageing_factor: float) -> Dict[str, Any]:
    """The battery capacity C = (I_standby T_standby + I_alarm T_alarm) k in ampere-hours, with the standby and alarm currents, their durations and the ageing and temperature factor k (at least 1)."""
    i_s, t_s = number(standby_a, "standby_a", non_negative=True), number(standby_h, "standby_h", positive=True)
    i_a, t_a = number(alarm_a, "alarm_a", non_negative=True), number(alarm_h, "alarm_h", positive=True)
    k = number(ageing_factor, "ageing_factor", positive=True)
    if k < 1.0:
        raise FireDetectionError("err_number", field="ageing_factor", rule="at least 1", value=k)
    standby, alarm = i_s * t_s, i_a * t_a
    return tag({"standby_ah": round(standby, 4), "alarm_ah": round(alarm, 4), "capacity_ah": round((standby + alarm) * k, 4), "ageing_factor": k})


def voltage_drop(current_a: float, length_m: float, section_mm2: float, *, supply_v: float, max_drop_pct: float, resistivity_ohm_mm2_m: Optional[float] = None) -> Dict[str, Any]:
    """Voltage drop of a two-conductor circuit of one-way length `length_m`: dU = I rho 2 L / S, its percentage of `supply_v` and the check against `max_drop_pct`."""
    i, length, s = number(current_a, "current_a", non_negative=True), number(length_m, "length_m", positive=True), number(section_mm2, "section_mm2", positive=True)
    v, limit = number(supply_v, "supply_v", positive=True), number(max_drop_pct, "max_drop_pct", positive=True)
    rho = number(COPPER_RESISTIVITY_OHM_MM2_M if resistivity_ohm_mm2_m is None else resistivity_ohm_mm2_m, "resistivity_ohm_mm2_m", positive=True)
    drop = i * rho * 2.0 * length / s
    pct = 100.0 * drop / v
    return tag({"drop_v": round(drop, 4), "drop_pct": round(pct, 4), "max_drop_pct": limit, "ok": pct <= limit, "end_voltage_v": round(v - drop, 4)})


def max_length_m(current_a: float, section_mm2: float, *, supply_v: float, max_drop_pct: float, resistivity_ohm_mm2_m: Optional[float] = None) -> float:
    """The one-way length at which the drop of `voltage_drop` reaches the limit."""
    i, s, v, limit = number(current_a, "current_a", positive=True), number(section_mm2, "section_mm2", positive=True), number(supply_v, "supply_v", positive=True), number(max_drop_pct, "max_drop_pct", positive=True)
    rho = number(COPPER_RESISTIVITY_OHM_MM2_M if resistivity_ohm_mm2_m is None else resistivity_ohm_mm2_m, "resistivity_ohm_mm2_m", positive=True)
    return round(limit / 100.0 * v * s / (i * rho * 2.0), 3)


def loop_check(devices: int, length_m: float, resistance_ohm: float, *, max_devices: int, max_length_m_: float, max_resistance_ohm: float) -> Dict[str, Any]:
    """The supervision of an addressable loop against the limits of the manufacturer (all given: they are vendor-specific): devices, cable length and loop resistance."""
    d, length, r = number(devices, "devices", non_negative=True), number(length_m, "length_m", positive=True), number(resistance_ohm, "resistance_ohm", non_negative=True)
    md, ml, mr = number(max_devices, "max_devices", positive=True), number(max_length_m_, "max_length_m_", positive=True), number(max_resistance_ohm, "max_resistance_ohm", positive=True)
    checks = {"devices": {"value": d, "limit": md, "ok": d <= md}, "length_m": {"value": length, "limit": ml, "ok": length <= ml}, "resistance_ohm": {"value": r, "limit": mr, "ok": r <= mr}}
    return tag({"checks": checks, "ok": all(c["ok"] for c in checks.values())})
