"""Permanent load and wind sensitivity of a PV structure (research-derived, pending verification): the arithmetic the memorandum and the client both need.

`dead_load`: the weight of the modules the structure carries (module mass from the data sheet times the count), per metre of table when the length is given. The mass of the module and of the
racking are the client's data: nothing is defaulted and a racking that was not given is reported as not given, never estimated.
`force_sensitivity`: the wind forces on the table for each net pressure coefficient of a list the client gives (the coefficient of an open monopitch table is a data of the client; a list shows how the
forces move with it).
"""
from typing import Any, Dict, Iterable, List, Optional

from epc_structures.reference import number, tag
from epc_structures.wind import table_wind_forces


def dead_load(module_mass_kg: float, modules: int, *, length_m: Optional[float] = None, racking_kg: Optional[float] = None) -> Dict[str, Any]:
    """{module_mass_kg, modules, total_module_mass_kg, per_metre_kg (None without a length), racking_kg (None when not given), total_kg (None without racking)}; masses in kilograms."""
    mass = number(module_mass_kg, "module_mass_kg", positive=True)
    count = number(modules, "modules", positive=True)
    total = mass * count
    out = {"module_mass_kg": mass, "modules": int(count), "total_module_mass_kg": round(total, 1), "per_metre_kg": None, "racking_kg": None, "total_kg": None}
    if length_m is not None:
        out["per_metre_kg"] = round(total / number(length_m, "length_m", positive=True), 2)
    if racking_kg is not None:
        racking = number(racking_kg, "racking_kg", non_negative=True)
        out["racking_kg"] = racking
        out["total_kg"] = round(total + racking, 1)
    return tag(out)


def force_sensitivity(pressure_pa: float, geometry: Dict[str, float], cp_values: Iterable[float]) -> Dict[str, Any]:
    """{pressure_pa, rows: [{cp_net, normal_n, vertical_n, horizontal_n}]}: the force on the table for each net coefficient (the same value for pressure and suction), in the order given."""
    values: List[float] = [number(c, "cp_net", positive=True) for c in cp_values]
    if not values:
        number(None, "cp_values", positive=True)
    rows = []
    for cp in values:
        case = table_wind_forces(pressure_pa, cp, cp, geometry)["cases"]["pressure"]
        rows.append({"cp_net": cp, "normal_n": case["normal_n"], "vertical_n": case["vertical_n"], "horizontal_n": case["horizontal_n"]})
    return tag({"pressure_pa": number(pressure_pa, "pressure_pa", positive=True), "area_m2": geometry["area_m2"], "rows": rows})
