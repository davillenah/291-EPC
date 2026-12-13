"""The wind and the lightning memoranda of the PV structure in stage 3 (WND-05, WND-11, WND-12): `engine_inputs["pv"]["structure"]` and `["lightning"]` -> `outputs["wind_memorandum"]`, `outputs["lightning_memorandum"]` and findings.

Research-Derived, Pending Verification (`epc_structures` and `epc_lightning`, data registered in their `norm_register/`): no primary standard was read. The discipline calculates nothing; it hands the client's section to
`epc_structures.wind_memorandum` and `epc_lightning.lightning_memorandum`. The net pressure coefficients, the wind speed, the soil data, the factors, the risk probabilities and the earthing data are the client's:

    "structure": {"method": "en1991-1-4", "site": {...}, "coefficients": {...}, "structure": {...}, "foundation": {...}, "thermal": {...}}      the keys of `examples/wind_table.json` of the engine
    "lightning": {"structure": {"location": "isolated"}, "site": {...}, "risk": {...}, "protection_level": "III", "rods": {...}, "earthing": {...}}      the keys of `examples/lightning_structure.json`

The geometry is taken from the ground layout of the run when the section does not give it (`table` from the layout tables, `front_clearance_m` of the layout; the lightning structure from the site and the highest edge).
A failed stability or foundation check is a `major` finding; everything else is a `note`. The texts carry both languages in `value` (the project state schema has no `i18n` field).
"""
import copy

ENGINE_WIND, ENGINE_LIGHTNING = "calculation/structures", "calculation/lightning"
FUNCTION_WIND, FUNCTION_LIGHTNING = "epc_structures.wind_memorandum", "epc_lightning.lightning_memorandum"
LABEL = "Research-Derived, Pending Verification"
KEYS = ("structure", "lightning")


def check(given, name):
    """The reasons a `structure` or `lightning` section cannot be used (empty when it is sound)."""
    return [] if isinstance(given, dict) and given else [f"`{name}` must be a non-empty object"]


def per_table(section):
    """True when the client's weight, supports and pile data are those of one table (else they are read as those of the whole plant)."""
    return (((section.get("structure") or {}).get("structure")) or {}).get("data_per") == "table"


def _layout_table(section, result):
    """The table of the ground layout as the wind geometry: {lowest_edge_height_m, depth_m, length_m, tilt_deg} or None without a layout."""
    layout = result.get("layout")
    if not layout:
        return None
    table, tilts = layout["table"], layout.get("tilts_deg") or {}
    count = 1 if per_table(section) else (layout.get("counts") or {}).get("tables", 1)      # the unit the weight, supports and piles refer to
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


def lightning_spec(section, wind, result):
    """The input of `lightning_memorandum`: the client's `lightning` section with the structure size taken from the site and the highest edge when it gives none."""
    spec = copy.deepcopy(section["lightning"])
    structure = spec.setdefault("structure", {})
    site = (result.get("layout") or {}).get("site") or {}
    height = ((wind or {}).get("results", {}).get("geometry") or {}).get("highest_edge_height_m")
    for key, value in (("length_m", site.get("width_m")), ("width_m", site.get("length_m")), ("height_m", height)):
        if key not in structure and value is not None:
            structure[key] = value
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
    if not (doc["inputs"].get("structure") or {}).get("data_per"):
        out.append(_finding(n + len(out), run_id, slug, "structure/data_basis", "note", "It is not stated whether the weight, supports and pile data are per table or for the whole plant: they are read as those of the whole plant.",
                            "No se indica si el peso, los apoyos y los datos de pilotes son por mesa o de toda la planta: se leen como los de toda la planta.", "the unit of the structure data stated", ["engine_inputs.pv.structure.structure.data_per"]))
    failed = sorted(k for k, ok in s["checks"].items() if not ok)
    if failed:
        out.append(_finding(n + len(out), run_id, slug, "structure/wind_check", "major", f"These checks of the wind memorandum fail: {', '.join(failed)}. {LABEL}.",
                            f"Estas verificaciones de la memoria de viento no se cumplen: {', '.join(failed)}. {LABEL}.", "every check of the memorandum passes", [f"engine {FUNCTION_WIND}"]))
    return out


def _lightning_findings(doc, n, run_id, slug):
    s, r = doc["summary"], doc["results"]
    parts_en = [f"collection area {r['exposure']['collection_area']['collection_area_m2']:g} m2, {r['exposure']['events']['nd_per_year']:.4g} dangerous events per year"]
    parts_es = [f"área de captación {r['exposure']['collection_area']['collection_area_m2']:g} m2, {r['exposure']['events']['nd_per_year']:.4g} eventos peligrosos por año"]
    if s["protection_needed"] is not None:
        parts_en.append("lightning protection is needed" if s["protection_needed"] else "the risk is under the tolerable one")
        parts_es.append("se necesita protección contra rayos" if s["protection_needed"] else "el riesgo está bajo el tolerable")
    if s["earthing_screening_ok"] is not None:
        parts_en.append("the ground potential rise passes the touch-voltage screening" if s["earthing_screening_ok"] else "the ground potential rise exceeds the tolerable touch voltage: the real touch and step voltages must be studied")
        parts_es.append("la elevación de potencial pasa el control de tensión de contacto" if s["earthing_screening_ok"] else "la elevación de potencial supera la tensión de contacto tolerable: deben estudiarse las tensiones reales de contacto y de paso")
    return [_finding(n, run_id, slug, "lightning/memorandum", "note", "Lightning and earthing memorandum: " + "; ".join(parts_en) + f". {LABEL}.", "Memoria de rayos y puesta a tierra: " + "; ".join(parts_es) + f". {LABEL}.",
                     "values verified by the engineer of record", [f"engine {FUNCTION_LIGHTNING}"])]


def _wind(section, result, run_id, slug, first_number, EC):
    """(wind memorandum with the dead load and the sensitivity, findings, calls) of the `structure` section."""
    import epc_structures
    from disciplines.electrical_lv.stages import pv_structure_loads as PL
    spec, extras = PL.split(wind_spec(section, result, slug))
    doc = epc_structures.wind_memorandum(spec)
    findings = _wind_findings(doc, first_number, run_id, slug)
    doc, extra, called = PL.attach(doc, extras, result, run_id, slug, first_number + len(findings), per_table(section))
    return doc, findings + extra, [EC.record_for(ENGINE_WIND, FUNCTION_WIND)] + [EC.record_for(ENGINE_WIND, f) for f in called]


def compute(section, result, run_id, slug, first_number):
    """(documents, findings, calls): `{"wind_memorandum": doc, "lightning_memorandum": doc}` for the sections given ({} otherwise); a bad section raises ValueError with the reason."""
    docs, findings, calls = {}, [], []
    if section.get("structure") is None and section.get("lightning") is None:
        return docs, findings, calls
    from disciplines.electrical_lv.stages import engine_calls as EC
    if section.get("structure") is not None:
        docs["wind_memorandum"], findings, calls = _wind(section, result, run_id, slug, first_number, EC)
    if section.get("lightning") is not None:
        import epc_lightning
        docs["lightning_memorandum"] = epc_lightning.lightning_memorandum(lightning_spec(section, docs.get("wind_memorandum"), result))
        findings += _lightning_findings(docs["lightning_memorandum"], first_number + len(findings), run_id, slug)
        calls.append(EC.record_for(ENGINE_LIGHTNING, FUNCTION_LIGHTNING))
    return docs, findings, calls
