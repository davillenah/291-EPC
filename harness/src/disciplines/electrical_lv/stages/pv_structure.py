"""The wind memorandum of the PV structure in stage 3 (WND-05): `engine_inputs["pv"]["structure"]` -> `outputs["wind_memorandum"]` and findings.

Research-Derived, Pending Verification (`epc_structures`, data registered in its `norm_register/`): no primary standard was read. The discipline calculates nothing; it hands the client's section to
`epc_structures.wind_memorandum`. The net pressure coefficients, the wind speed, the soil data and the factors are the client's:

    "structure": {"method": "en1991-1-4" or "asce7", "site": {...}, "coefficients": {...}, "structure": {...}, "foundation": {...}, "thermal": {...}}      the keys of `examples/wind_table.json` of the engine

The geometry is taken from the ground layout of the run when the section does not give it (`table` from the layout tables, `front_clearance_m` of the layout). The lightning memorandum comes with the lightning port.
A failed stability or foundation check is a `major` finding; everything else is a `note`. The texts carry both languages in `value` (the project state schema has no `i18n` field).
"""
import copy

ENGINE_WIND = "calculation/structures"
FUNCTION_WIND = "epc_structures.wind_memorandum"
LABEL = "Research-Derived, Pending Verification"
KEYS = ("structure",)


def check(given, name):
    """The reasons a `structure` or `lightning` section cannot be used (empty when it is sound)."""
    return [] if isinstance(given, dict) and given else [f"`{name}` must be a non-empty object"]


def _layout_table(section, result):
    """The table of the ground layout as the wind geometry: {lowest_edge_height_m, depth_m, length_m, tilt_deg} or None without a layout."""
    layout = result.get("layout")
    if not layout:
        return None
    table, tilts = layout["table"], layout.get("tilts_deg") or {}
    count = (layout.get("counts") or {}).get("tables", 1)
    clearance = (section.get("layout") or {}).get("front_clearance_m")
    if clearance is None or not tilts:
        return None
    return {"lowest_edge_height_m": clearance, "depth_m": table["slope_m"], "length_m": round(table["width_m"] * count, 4), "tilt_deg": float(next(iter(tilts.values())))}


def wind_spec(section, result, slug):
    """The input of `wind_memorandum`: the client's `structure` section with the table taken from the layout when it gives none."""
    spec = copy.deepcopy(section["structure"])
    spec.setdefault("project", slug)
    if "table" not in spec:
        table = _layout_table(section, result)
        if table is None:
            raise ValueError("`structure.table` is missing and the run has no ground layout with `front_clearance_m` to take it from")
        spec["table"] = table
    return spec


def _finding(n, run_id, slug, field, severity, en, es, expected, evidence):
    return {"id": f"F-{n:04d}", "run_id": run_id, "verifier": "calc-check", "severity": severity, "document": slug, "field": field, "value": {"en": en, "es": es}, "expected": expected,
            "clause": "WND: research-derived, pending verification", "action": "Verify the formulas, the coefficients and the inputs with the standards and the structure data / Verifique las fórmulas, los coeficientes y los datos con las normas y los datos de la estructura.",
            "evidence": evidence, "status": "open"}


def _wind_findings(doc, n, run_id, slug):
    s, r = doc["summary"], doc["results"]
    q = r["wind"].get("qp_pa", r["wind"].get("q_pa"))
    en = (f"Wind memorandum ({r['wind']['method']}): velocity pressure {q} Pa at {r['wind']['height_m']:g} m, suction {r['forces']['cases']['suction']['normal_n']:.0f} N on the table; "
          f"resisted by {s['resisted_by']}; per support {s['per_support_tension_n']:.0f} N of tension and {s['per_support_shear_n']:.0f} N of shear; ballast asked if resisted by weight: {s['required_ballast_kg']:.0f} kg. {LABEL}.")
    es = (f"Memoria de viento ({r['wind']['method']}): presión de velocidad {q} Pa a {r['wind']['height_m']:g} m, succión {r['forces']['cases']['suction']['normal_n']:.0f} N sobre la mesa; "
          f"resistida por {s['resisted_by']}; por apoyo {s['per_support_tension_n']:.0f} N de tracción y {s['per_support_shear_n']:.0f} N de corte; lastre pedido si resiste el peso: {s['required_ballast_kg']:.0f} kg. {LABEL}.")
    out = [_finding(n, run_id, slug, "structure/wind_memorandum", "note", en, es, "values verified by the engineer of record", [f"engine {FUNCTION_WIND}"])]
    failed = sorted(k for k, ok in s["checks"].items() if not ok)
    if failed:
        out.append(_finding(n + 1, run_id, slug, "structure/wind_check", "major", f"These checks of the wind memorandum fail: {', '.join(failed)}. {LABEL}.",
                            f"Estas verificaciones de la memoria de viento no se cumplen: {', '.join(failed)}. {LABEL}.", "every check of the memorandum passes", [f"engine {FUNCTION_WIND}"]))
    return out


def compute(section, result, run_id, slug, first_number):
    """(documents, findings, calls): `{"wind_memorandum": doc}` when the section gives `structure` ({} otherwise); a bad section raises ValueError with the reason."""
    if section.get("structure") is None:
        return {}, [], []
    from disciplines.electrical_lv.stages import engine_calls as EC
    import epc_structures
    doc = epc_structures.wind_memorandum(wind_spec(section, result, slug))
    return {"wind_memorandum": doc}, _wind_findings(doc, first_number, run_id, slug), [EC.record_for(ENGINE_WIND, FUNCTION_WIND)]
