"""The wind calculation memorandum of a structure (research-derived, pending verification): one call runs the chain and returns the document as data.

Chain: velocity pressure (EN 1991-1-4 style or ASCE 7 style) at the highest edge -> forces on the table from the client's net pressure coefficients -> stability (sliding, overturning, uplift, ballast) ->
optional foundation checks (pile pull-out, short pile under lateral load, footing pressure) -> optional thermal movement. Every number comes from the functions of this engine; every constant says it is
Research-Derived, Pending Verification and the sources are listed. The client's inputs (wind speed, coefficients, soil, factors) are never defaulted. Pure: the same input gives the same document.
"""
import copy
from typing import Any, Dict, List

from epc_structures import foundations, stability as stab, thermal, wind
from epc_structures.errors import StructuresError
from epc_structures.messages import text
from epc_structures.reference import choice, reference, tag

METHODS = ("en1991-1-4", "asce7")
RESISTED_BY = ("weight", "foundations")
SOURCES = [
    "Research record docs/governance/RESEARCH_PV_WIND_STRUCTURE.md (2026-11-30): two low-effort research passes; no primary standard was read.",
    "EN 1991-1-4 (terrain categories, roughness and peak velocity pressure): constants from a secondary page and the author's memory; Table 7.6 and the national annex were not obtained.",
    "ASCE 7-16/7-22 chapter 26 (exposure constants, velocity pressure): search snippets; chapter 29 coefficients were not obtained.",
    "Statics of sliding, overturning and uplift: textbook equilibrium; the partial factors and the friction coefficient are the client's inputs.",
    "Pile pull-out, Broms (1964) short pile, footing pressure: textbook formulas from the author's memory; soil data are the client's inputs.",
]


def _need(spec: Dict[str, Any], key: str) -> Dict[str, Any]:
    section = spec.get(key)
    if not isinstance(section, dict):
        raise StructuresError("err_document", detail=f"`{key}` is missing or not an object")
    return section


def _pressure(spec: Dict[str, Any], height_m: float) -> Dict[str, Any]:
    site, method = _need(spec, "site"), choice(spec.get("method"), "method", METHODS)
    try:
        if method == "en1991-1-4":
            return wind.en_velocity_pressure(site["basic_wind_speed_ms"], height_m, site["terrain"], air_density_kg_m3=site.get("air_density_kg_m3"))
        return wind.asce_velocity_pressure(site["basic_wind_speed_ms"], height_m, site["exposure"], kzt=site.get("kzt", 1.0), ke=site.get("ke", 1.0), kd=site.get("kd"))
    except KeyError as exc:
        raise StructuresError("err_document", detail=f"`site.{exc.args[0]}` is missing") from exc


def _stability(spec: Dict[str, Any], forces: Dict[str, Any], geometry: Dict[str, float]) -> Dict[str, Any]:
    s, cases = _need(spec, "structure"), forces["cases"]
    horizontal = max(cases["pressure"]["horizontal_n"], cases["suction"]["horizontal_n"])
    try:
        return stab.stability(s["weight_n"], horizontal, cases["suction"]["vertical_n"], wind_height_m=s.get("wind_height_m", geometry["centre_height_m"]), base_width_m=s["base_width_m"],
                              weight_lever_m=s["weight_lever_m"], uplift_lever_m=s.get("uplift_lever_m", s["base_width_m"] / 2.0), friction=s["friction"], gamma_g=s["gamma_g"], gamma_w=s["gamma_w"],
                              supports_per_line=s.get("supports_per_line", 1), ballast_lever_m=s.get("ballast_lever_m"))
    except KeyError as exc:
        raise StructuresError("err_document", detail=f"`structure.{exc.args[0]}` is missing") from exc


def _foundation(spec: Dict[str, Any], result: Dict[str, Any]) -> Dict[str, Any]:
    given, out = spec.get("foundation") or {}, {}
    tension = result["per_support_tension_n"]
    try:
        if "pile" in given:
            out["pile_pullout"] = foundations.pile_pullout(demand_n=tension, **given["pile"])
        if "lateral" in given:                       # the shear of a support is the factored horizontal force over the two support lines, unless the client gives the demand
            out["lateral"] = foundations.broms_short_cohesionless(**dict({"demand_n": result["per_support_shear_n"]}, **given["lateral"]))
        if "footing" in given:
            out["footing"] = foundations.footing_pressure(**given["footing"])
    except TypeError as exc:
        raise StructuresError("err_document", detail=f"`foundation`: {exc}") from exc
    return out


def _thermal(spec: Dict[str, Any], length_m: float) -> Dict[str, Any]:
    given = spec.get("thermal")
    if not given:
        return {}
    run = thermal.expansion(given.get("run_length_m", length_m), given["temperature_swing_k"], given["material"])
    return {"expansion": run, "joints": thermal.joints_needed(run["expansion_mm"], given["movement_per_joint_mm"])} if "movement_per_joint_mm" in given else {"expansion": run}


def _warnings(spec: Dict[str, Any], geometry: Dict[str, float]) -> List[str]:
    out = ["The table is treated as one block with a single net coefficient for pressure and one for suction: no edge or corner zones, no row shielding, no dynamic amplification (flutter, galloping, vortex shedding) and no load combinations with snow or thermal loads.",
           "A raised, exposed table may be outside the validity of the coefficients of the standards (a source says wind-tunnel data would be needed): the coefficients are the client's and must be justified.",
           "Wind from one direction at a time; the stability model is two support lines across the wind."]
    if geometry["length_m"] > 100.0:
        out.append(f"The run is {geometry['length_m']:g} m long: thermal expansion joints and the variation of wind along the length are not designed here.")
    return out


def _summary(spec: Dict[str, Any], result: Dict[str, Any], foundation: Dict[str, Any]) -> Dict[str, Any]:
    """`resisted_by` "weight" (ballast: the three stability checks count) or "foundations" (piles or anchors: the foundation checks count and the weight checks are informative)."""
    resisted = choice(_need(spec, "structure").get("resisted_by", "weight"), "structure.resisted_by", RESISTED_BY)
    parts = {} if resisted == "foundations" else {k: c["ok"] for k, c in result["checks"].items()}
    parts.update({k: v["ok"] for k, v in foundation.items()})
    return {"resisted_by": resisted, "all_checks_ok": bool(parts) and all(parts.values()), "checks": parts, "required_ballast_kg": result["required_ballast_kg"], "governing": result["governing"],
            "per_support_tension_n": result["per_support_tension_n"], "per_support_shear_n": result["per_support_shear_n"]}


def wind_memorandum(spec: Dict[str, Any]) -> Dict[str, Any]:
    """The wind calculation memorandum of the structure `spec` (see the module docstring and `examples/wind_table.json`): {document, label, status, inputs, results, summary, assumptions, warnings, sources, not_obtained}."""
    if not isinstance(spec, dict):
        raise StructuresError("err_document", detail="the input must be an object")
    t = _need(spec, "table")
    try:
        geometry = wind.table_geometry(t["lowest_edge_height_m"], t["depth_m"], t["length_m"], t["tilt_deg"])
        c = _need(spec, "coefficients")
        pressure = _pressure(spec, geometry["highest_edge_height_m"])
        forces = wind.table_wind_forces(pressure.get("qp_pa", pressure.get("q_pa")), c["cp_net_pressure"], c["cp_net_suction"], geometry)
    except KeyError as exc:
        raise StructuresError("err_document", detail=f"`{exc.args[0]}` is missing") from exc
    stability = _stability(spec, forces, geometry)
    foundation = _foundation(spec, stability)
    results = {"geometry": geometry, "wind": pressure, "forces": forces, "stability": stability, "foundation": foundation, "thermal": _thermal(spec, geometry["length_m"])}
    return tag({"document": "wind_memorandum", "title": {"en": "Wind calculation memorandum", "es": "Memoria de cálculo de viento"}, "project": spec.get("project"), "inputs": copy.deepcopy(spec),
                "results": results, "summary": _summary(spec, stability, foundation), "assumptions": [text("unverified")], "warnings": _warnings(spec, geometry), "sources": list(SOURCES),
                "not_obtained": [{"id": k, "en": v["en"], "es": v["es"]} for k, v in reference()["not_obtained"].items()]})
