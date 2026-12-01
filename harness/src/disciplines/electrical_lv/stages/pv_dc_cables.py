"""The DC string cables of the plant in stage 3 (PV-15): `engine_inputs["pv"]["dc_cables"]` -> `outputs["dc_cables"]` and its findings.

Research-Derived, Pending Verification (`epc_pv/data/dc_cable_reference.json`, registered in `epc_pv/norm_register/dc_cables.json`): nothing here is from a standard the owner supplied.
The discipline calculates nothing. It hands each array to `epc_pv.size_string_cable` with what the engineer gave and what the AC sizing engine knows:

    "dc_cables": {"length_m": 120, "ambient_c": 45, "installation": "single_on_surface", "max_drop_pct": 1.0}     the last one is optional

  length_m       the one-way length of the longest string cable of the plant, in metres (the engines compute no cable length: it is not invented)
  ambient_c      the ambient temperature the cable runs in, in degrees Celsius
  installation   `free_in_air`, `single_on_surface` or `touching_on_surface` (the columns of the ampacity table)
  max_drop_pct   the limit of the voltage drop of a string cable; without it the reference proposes one (pending review)

For each array the stage gives the section, the design current, the ampacity, the drop and the label; a `note` finding says the values are research-derived, and a `major` finding says that
no section of the table serves the string (parallel or larger cables are not calculated: PRB-04, PV-15). The string cable is the same for every string of an array. The text of the
findings carries both languages in `value` (the project state schema has no `i18n` field).
"""
KEYS = ("length_m", "ambient_c", "installation", "max_drop_pct")
REQUIRED = ("length_m", "ambient_c", "installation")
ENGINE = "calculation/pv"
FUNCTION = "epc_pv.size_string_cable"
AC_ENGINE = "calculation/feeder_sizing"
AC_FUNCTION = "epc_feeder_sizing.resistencia_ohm_km"
LABEL = "Research-Derived, Pending Verification"


def check(given):
    """The reasons a `dc_cables` section cannot be used (empty when it is sound): a missing required key, an unknown key."""
    if not isinstance(given, dict):
        return ["`dc_cables` must be an object"]
    out = [f"`dc_cables.{k}` is required (no default)" for k in REQUIRED if k not in given]
    return out + [f"`dc_cables.{k}`: unknown input" for k in sorted(set(given) - set(KEYS))]


def _finding(n, run_id, slug, field, severity, value, expected, action, evidence):
    return {"id": f"F-{n:04d}", "run_id": run_id, "verifier": "calc-check", "severity": severity, "document": slug, "field": field, "value": value, "expected": expected,
            "clause": "PV-15: research-derived, pending verification", "action": action, "evidence": evidence, "status": "open"}


def compute(section, result, run_id, slug, first_number):
    """(rows, findings, calls) of the DC cables of the arrays of `result` (the engine result of stage 3) with `section["dc_cables"]`; ([], [], []) without the section."""
    given = section.get("dc_cables")
    if given is None:
        return [], [], []
    import epc_pv
    from epc_feeder_sizing.api import resistencia_ohm_km
    from disciplines.electrical_lv.stages import engine_calls as EC
    temp = epc_pv.dc_cable_conductor_temp_c()
    resistance = {s: resistencia_ohm_km(s, "cu", temp) for s in epc_pv.dc_cable_sections(given["installation"])}
    modules = {str(a["id"]): a["module"] for a in section["document"]["arrays"]}
    rows, findings = [], []
    for array in result["arrays"]:
        module = modules[str(array["id"])]
        string = {"isc_a": module["isc_a"], "imp_a": module["imp_a"], "vmp_v": module["vmp_v"], "n_series": array["strings"]["n_series"]}
        size = epc_pv.size_string_cable(string, length_m=given["length_m"], ambient_c=given["ambient_c"], installation=given["installation"], resistance_ohm_km=resistance,
                                        max_drop_pct=given.get("max_drop_pct"))
        rows.append({"array": array["id"], "length_m": given["length_m"], "ambient_c": given["ambient_c"], **size})
        number = first_number + len(findings)
        if size["ok"]:
            value = {"en": f"Array {array['id']}: {size['section_mm2']} mm2 copper, {size['design_current_a']} A design current, {size['ampacity_a']} A ampacity, {size['drop_pct']} % drop (limit {size['limit_pct']} %). {LABEL}.",
                     "es": f"Arreglo {array['id']}: {size['section_mm2']} mm2 de cobre, corriente de diseño {size['design_current_a']} A, ampacidad {size['ampacity_a']} A, caída {size['drop_pct']} % (límite {size['limit_pct']} %). Research-Derived, Pending Verification (derivado de investigación, pendiente de verificación)."}
            findings.append(_finding(number, run_id, slug, f"dc_cable/{array['id']}", "note", value, "values confirmed by the owner with the data sheet of the cable bought",
                                     "Confirm the ampacity, the ambient factor and the drop limit with the owner and the maker's table before building / Confirme la ampacidad, el factor de ambiente y el límite de caída con el dueño y la tabla del fabricante antes de construir.",
                                     [f"engine {FUNCTION}", "epc_pv/data/dc_cable_reference.json"]))
        else:
            findings.append(_finding(number, run_id, slug, f"dc_cable/{array['id']}/sized", "major", size["message"], "a section of the table that carries the current and keeps the drop",
                                     "No cable is chosen for this string. Shorten the run, accept a larger drop with the owner, or add the data of a larger cable to the reference; parallel conductors are not calculated / No se elige cable para este string. Acorte el tramo, acepte una caída mayor con el dueño o agregue los datos de un cable mayor; no se calculan conductores en paralelo.",
                                     [f"engine {FUNCTION}", f"largest section checked: {size.get('largest_checked_mm2')} mm2"]))
    return rows, findings, [EC.record_for(ENGINE, FUNCTION), EC.record_for(AC_ENGINE, AC_FUNCTION)]
