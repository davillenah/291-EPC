"""Wind action on an exposed table (research-derived, pending verification).

Two velocity-pressure methods, each a closed form with its constants in `data/structures_reference.json`:
  `en_velocity_pressure`    EN 1991-1-4 style: terrain category -> roughness factor c_r(z) = k_r ln(z / z0), mean speed v_m = c_r c0 v_b, turbulence I_v = kI / (c0 ln(z / z0)), peak pressure q_p = (1 + 7 I_v) 0.5 rho v_m^2.
  `asce_velocity_pressure`  ASCE 7 style: K_z = 2.01 (z / z_g)^(2 / alpha), q = 0.613 K_z K_zt K_d K_e V^2 (SI).
`table_geometry` and `table_wind_forces` turn a pressure into forces on an inclined open table. The net pressure coefficients are INPUTS (the research could not obtain them from a standard; the choice of method for an elevated
exposed table is an open owner decision, WND-03). Pure functions: every datum is an argument.
"""
import math
from typing import Any, Dict, Optional

from epc_structures.errors import StructuresError
from epc_structures.reference import choice, number, reference, tag


def _en_height(height_m: float, ref: Dict[str, Any], zmin: float) -> float:
    zmax = ref["zmax_m"]
    if height_m > zmax:
        raise StructuresError("err_height_range", height_m=height_m, low=zmin, high=zmax)
    return max(height_m, zmin)


def en_velocity_pressure(basic_speed_ms: float, height_m: float, terrain: str, *, air_density_kg_m3: Optional[float] = None, directional_factor: Optional[float] = None,
                         season_factor: Optional[float] = None) -> Dict[str, Any]:
    """{qp_pa, vm_ms, cr, iv, kr, ...}: peak velocity pressure at `height_m` for a terrain category (0, I, II, III, IV). Omitted factors take the reference values (pending review)."""
    ref = reference()["wind_en1991_1_4"]
    vb, z = number(basic_speed_ms, "basic_speed_ms", positive=True), number(height_m, "height_m", positive=True)
    cat = ref["terrain_categories"][choice(terrain, "terrain", ref["terrain_categories"])]
    rho = number(ref["air_density_kg_m3"] if air_density_kg_m3 is None else air_density_kg_m3, "air_density_kg_m3", positive=True)
    cdir = number(ref["directional_factor"] if directional_factor is None else directional_factor, "directional_factor", positive=True)
    cseason = number(ref["season_factor"] if season_factor is None else season_factor, "season_factor", positive=True)
    zeff = _en_height(z, ref, cat["zmin_m"])
    kr = ref["kr_factor"] * (cat["z0_m"] / ref["z0_ii_m"]) ** ref["kr_exponent"]
    ln_z = math.log(zeff / cat["z0_m"])
    cr, c0 = kr * ln_z, ref["orography_c0"]
    vm = cr * c0 * cdir * cseason * vb
    iv = ref["turbulence_kI"] / (c0 * ln_z)
    qp = (1.0 + ref["peak_factor_k"] * iv) * 0.5 * rho * vm * vm
    return tag({"method": "en1991-1-4", "terrain": terrain, "height_m": z, "effective_height_m": zeff, "kr": round(kr, 5), "cr": round(cr, 5), "vm_ms": round(vm, 4), "iv": round(iv, 5),
                "qp_pa": round(qp, 3), "qb_pa": round(0.5 * rho * (vb * cdir * cseason) ** 2, 3), "air_density_kg_m3": rho,
                "basic_speed_ms": vb, "z0_m": cat["z0_m"], "orography_c0": c0, "directional_factor": cdir, "season_factor": cseason, "peak_factor_k": ref["peak_factor_k"]})


def asce_velocity_pressure(basic_speed_ms: float, height_m: float, exposure: str, *, kzt: float = 1.0, ke: float = 1.0, kd: Optional[float] = None) -> Dict[str, Any]:
    """{q_pa, kz, ...}: velocity pressure at `height_m` for an exposure (B, C, D). `kzt` (topography) and `ke` (ground elevation) are 1.0 for flat sea-level ground; `kd` omitted takes the reference value."""
    ref = reference()["wind_asce7"]
    v, z = number(basic_speed_ms, "basic_speed_ms", positive=True), number(height_m, "height_m", positive=True)
    exp = ref["exposures"][choice(exposure, "exposure", ref["exposures"])]
    kzt, ke = number(kzt, "kzt", positive=True), number(ke, "ke", positive=True)
    kd = number(ref["kd_default"] if kd is None else kd, "kd", positive=True)
    zeff = max(z, ref["z_floor_m"])
    kz = 2.01 * (zeff / exp["zg_m"]) ** (2.0 / exp["alpha"])
    q = ref["velocity_pressure_coefficient_si"] * kz * kzt * kd * ke * v * v
    return tag({"method": "asce7", "exposure": exposure, "height_m": z, "effective_height_m": zeff, "kz": round(kz, 5), "kzt": kzt, "kd": kd, "ke": ke, "q_pa": round(q, 3),
                "basic_speed_ms": v, "zg_m": exp["zg_m"], "alpha": exp["alpha"], "q_coefficient": ref["velocity_pressure_coefficient_si"]})


def table_geometry(lowest_edge_height_m: float, depth_m: float, length_m: float, tilt_deg: float) -> Dict[str, float]:
    """The plane of a table: area, the heights of its highest edge and centre. `depth_m` is measured along the slope; the highest edge is the reference height of the wind (the safe side)."""
    h, d, length = number(lowest_edge_height_m, "lowest_edge_height_m", non_negative=True), number(depth_m, "depth_m", positive=True), number(length_m, "length_m", positive=True)
    tilt = number(tilt_deg, "tilt_deg", non_negative=True)
    if tilt > 90.0:
        raise StructuresError("err_number", field="tilt_deg", rule="up to 90", value=tilt_deg)
    rise = d * math.sin(math.radians(tilt))
    return {"lowest_edge_height_m": h, "highest_edge_height_m": round(h + rise, 4), "centre_height_m": round(h + rise / 2.0, 4), "depth_m": d, "length_m": length, "tilt_deg": tilt,
            "area_m2": round(d * length, 4), "footprint_depth_m": round(d * math.cos(math.radians(tilt)), 4)}


def table_wind_forces(pressure_pa: float, cp_net_pressure: float, cp_net_suction: float, geometry: Dict[str, float]) -> Dict[str, Any]:
    """The forces of the two worst cases on the table (newtons): `pressure` (toward the surface) and `suction` (away from it).

    The net coefficients are MAGNITUDES given by the client from a standard or a wind-tunnel study. The force is normal to the plane, F = q c_p A; its components are vertical F cos(tilt) and horizontal F sin(tilt).
    """
    q = number(pressure_pa, "pressure_pa", positive=True)
    cp_p, cp_s = number(cp_net_pressure, "cp_net_pressure", non_negative=True), number(cp_net_suction, "cp_net_suction", non_negative=True)
    area, tilt = geometry["area_m2"], math.radians(geometry["tilt_deg"])
    out = {}
    for case, cp in (("pressure", cp_p), ("suction", cp_s)):
        normal = q * cp * area
        out[case] = {"cp_net": cp, "normal_n": round(normal, 2), "vertical_n": round(normal * math.cos(tilt), 2), "horizontal_n": round(normal * math.sin(tilt), 2)}
    return tag({"pressure_pa": q, "area_m2": area, "cases": out})
