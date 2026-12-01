"""The DC string protection of the plant in stage 3 (PV-16): `engine_inputs["pv"]["dc_protection"]` -> `outputs["dc_protection"]` and its findings.

Research-Derived, Pending Verification (`epc_pv/data/dc_protection_reference.json`, registered in `epc_pv/norm_register/dc_protection.json`): every source is secondary and nothing is from a
standard the owner supplied. The discipline calculates nothing; it hands each array to `epc_pv.string_fuse`:

    "dc_protection": {"module_max_series_fuse_a": 20, "fuse_ratings_a": [10, 12, 15, 16, 20, 25]}      both are optional; an empty object asks for the window alone

  module_max_series_fuse_a   the maximum series fuse rating of the module datasheet; without it the stage cannot tell whether a fuse is needed
  fuse_ratings_a             the ratings of the maker's catalogue; without them the stage gives the window and chooses nothing (the standard list was not confirmed)

The strings in parallel on an input are the engine's `strings_per_mppt`. Each array gets a `note` finding with the window, the need and the rating; a `major` finding says that the readings of the
sources cannot all be met (`conflict`); one `note` carries the research findings on the residual current device, the rapid shutdown, the DC isolator and the surge protection, which the harness
does not size. The texts carry both languages in `value` (the project state schema has no `i18n` field).
"""
KEYS = ("module_max_series_fuse_a", "fuse_ratings_a")
ENGINE = "calculation/pv"
FUNCTION = "epc_pv.string_fuse"
LABEL = "Research-Derived, Pending Verification"


def check(given):
    """The reasons a `dc_protection` section cannot be used (empty when it is sound)."""
    if not isinstance(given, dict):
        return ["`dc_protection` must be an object"]
    out = [f"`dc_protection.{k}`: unknown input" for k in sorted(set(given) - set(KEYS))]
    value = given.get("module_max_series_fuse_a")
    if value is not None and (isinstance(value, bool) or not isinstance(value, (int, float)) or value <= 0):
        out.append("`dc_protection.module_max_series_fuse_a` must be a number above 0")
    ratings = given.get("fuse_ratings_a")
    if ratings is not None and not (isinstance(ratings, list) and ratings and all(isinstance(r, (int, float)) and not isinstance(r, bool) and r > 0 for r in ratings)):
        out.append("`dc_protection.fuse_ratings_a` must be a non-empty list of numbers above 0")
    return out


def _finding(n, run_id, slug, field, severity, value, expected, action, evidence):
    return {"id": f"F-{n:04d}", "run_id": run_id, "verifier": "calc-check", "severity": severity, "document": slug, "field": field, "value": value, "expected": expected,
            "clause": "PV-16: research-derived, pending verification", "action": action, "evidence": evidence, "status": "open"}


def _sentence(array, fuse):
    need = {True: ("a string fuse is needed", "hace falta fusible de string"), False: ("no string fuse is needed", "no hace falta fusible de string"),
            None: ("whether a fuse is needed cannot be told", "no se puede saber si hace falta fusible")}[fuse["fuse_needed"]]
    chosen = (f"rating chosen: {fuse['selected_a']} A", f"corriente elegida: {fuse['selected_a']} A") if fuse["selected_a"] is not None else ("no rating chosen", "no se eligió corriente")
    window = (f"window {fuse['lower_a']} to {fuse['upper_a']} A", f"ventana de {fuse['lower_a']} a {fuse['upper_a']} A")
    return {"en": f"Array {array}: {need[0]}; {window[0]}; {chosen[0]}. {LABEL}.",
            "es": f"Arreglo {array}: {need[1]}; {window[1]}; {chosen[1]}. Research-Derived, Pending Verification (derivado de investigación, pendiente de verificación)."}


def compute(section, result, run_id, slug, first_number):
    """(rows, findings, calls) of the string protection of the arrays of `result` with `section["dc_protection"]`; ([], [], []) without the section."""
    given = section.get("dc_protection")
    if given is None:
        return [], [], []
    import epc_pv
    from disciplines.electrical_lv.stages import engine_calls as EC
    modules = {str(a["id"]): a["module"] for a in section["document"]["arrays"]}
    rows, findings = [], []
    for array in result["arrays"]:
        fuse = epc_pv.string_fuse(modules[str(array["id"])]["isc_a"], int(array["strings"]["strings_per_mppt"]), module_max_series_fuse_a=given.get("module_max_series_fuse_a"),
                                  fuse_ratings_a=given.get("fuse_ratings_a"))
        rows.append({"array": array["id"], **fuse})
        number = first_number + len(findings)
        if fuse["conflict"]:
            findings.append(_finding(number, run_id, slug, f"dc_fuse/{array['id']}/conflict", "major", fuse["message"], "a rating inside the window",
                                     "Decide the fuse with the owner and the module datasheet; no rating is chosen / Decida el fusible con el dueño y la hoja de datos del módulo; no se elige corriente.",
                                     [f"engine {FUNCTION}", "epc_pv/data/dc_protection_reference.json"]))
        else:
            findings.append(_finding(number, run_id, slug, f"dc_fuse/{array['id']}", "note", _sentence(array["id"], fuse), "values confirmed by the owner with the standard and the maker's catalogue",
                                     "Confirm the window and the rating with the owner, the module datasheet and the maker's catalogue / Confirme la ventana y la corriente con el dueño, la hoja de datos del módulo y el catálogo del fabricante.",
                                     [f"engine {FUNCTION}", "epc_pv/data/dc_protection_reference.json"]))
    texts = epc_pv.dc_protection_notes()
    findings.append(_finding(first_number + len(findings), run_id, slug, "dc_protection/notes", "note", {"en": " ".join(t["en"] for t in texts), "es": " ".join(t["es"] for t in texts)},
                             "the isolator, the surge protection, the residual current device and the rapid shutdown chosen with the standard in hand",
                             "The harness does not size these devices: take them from the standard and the inverter manual / El harness no dimensiona estos dispositivos: tómelos de la norma y del manual del inversor.",
                             ["epc_pv/data/dc_protection_reference.json (notes)"]))
    return rows, findings, [EC.record_for(ENGINE, FUNCTION)]
