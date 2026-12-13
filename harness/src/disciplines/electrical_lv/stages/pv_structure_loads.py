"""The dead load and the wind sensitivity of the PV structure in stage 3 (STR-01, WND-05): extra keys of `engine_inputs["pv"]["structure"]`, added to the wind memorandum.

    "structure": {..., "module_mass_kg": 38.3, "racking_kg": 500, "cp_sensitivity": [0.5, 1.0, 1.5, 2.0]}      all three optional

  module_mass_kg   the mass of one module (data sheet); without it the catalogue is asked (`epc_pv.equipment.module_weight_kg`) and, if it has none, the dead load is not computed and a note says so
  racking_kg       the mass of the racking and its anchors; never estimated: without it the total is reported as not given
  cp_sensitivity   net pressure coefficients to try: the force on the table for each one (the coefficient is the client's, a list shows how the force moves with it)

The discipline calculates nothing: `epc_structures.dead_load` and `epc_structures.force_sensitivity` do. Research-Derived, Pending Verification.
"""
EXTRA_KEYS = ("module_mass_kg", "racking_kg", "cp_sensitivity")
ENGINE = "calculation/structures"
LABEL = "Research-Derived, Pending Verification"


def split(spec):
    """(spec without the extra keys, the extra keys given): the wind memorandum reads only its own keys."""
    spec = dict(spec)
    return spec, {k: spec.pop(k) for k in EXTRA_KEYS if k in spec}


def table_modules(result, one_table=False):
    """The modules the structure carries: those of the tables of the ground layout (of the fullest one when the data are per table), else all the modules of the plant."""
    tables = (result.get("layout") or {}).get("tables")
    if tables and one_table:
        return max(int(t["modules"]) for t in tables)
    return sum(int(t["modules"]) for t in tables) if tables else int(result["counts"]["modules"])


def module_mass(extras, result):
    """(mass in kg, where it comes from) or (None, None): the client's, else the catalogue's for the module outline of the layout."""
    if extras.get("module_mass_kg") is not None:
        return extras["module_mass_kg"], "client"
    dims = (result.get("layout") or {}).get("module_dimensions_mm")
    if dims:
        from epc_pv import equipment
        mass = equipment.module_weight_kg(dims)
        if mass is not None:
            return mass, "catalogue"
    return None, None


def _finding(n, run_id, slug, field, en, es, evidence):
    return {"id": f"F-{n:04d}", "run_id": run_id, "verifier": "calc-check", "severity": "note", "document": slug, "field": field, "value": {"en": en, "es": es},
            "expected": "values verified by the engineer of record", "clause": "STR-01: research-derived, pending verification",
            "action": "Verify the masses and the coefficients with the data sheets and the structure data / Verifique las masas y los coeficientes con las hojas de datos y los datos de la estructura",
            "evidence": evidence, "status": "open"}


def _dead_load_finding(dead, n, run_id, slug):
    if dead is None:
        return _finding(n, run_id, slug, "structure/dead_load", "Dead load not computed: the mass of the module is not given and the catalogue has none for this module. Give `module_mass_kg` from the data sheet.",
                        "Carga permanente no calculada: no se dio la masa del módulo y el catálogo no la tiene para este módulo. Indique `module_mass_kg` de la hoja de datos.", [])
    racking = f"racking {dead['racking_kg']:g} kg, total {dead['total_kg']:g} kg" if dead["racking_kg"] is not None else "racking not given"
    racking_es = f"estructura soporte {dead['racking_kg']:g} kg, total {dead['total_kg']:g} kg" if dead["racking_kg"] is not None else "estructura soporte no indicada"
    per_m = f", {dead['per_metre_kg']:g} kg per metre of table" if dead["per_metre_kg"] is not None else ""
    per_m_es = f", {dead['per_metre_kg']:g} kg por metro de mesa" if dead["per_metre_kg"] is not None else ""
    return _finding(n, run_id, slug, "structure/dead_load",
                    f"Dead load of the modules: {dead['modules']} x {dead['module_mass_kg']:g} kg = {dead['total_module_mass_kg']:g} kg{per_m}; {racking}. {LABEL}.",
                    f"Carga permanente de los módulos: {dead['modules']} x {dead['module_mass_kg']:g} kg = {dead['total_module_mass_kg']:g} kg{per_m_es}; {racking_es}. Research-Derived, Pending Verification (derivado de investigación, pendiente de verificación).",
                    ["engine epc_structures.dead_load"])


def attach(doc, extras, result, run_id, slug, first_number, one_table=False):
    """(doc with `dead_load` and `sensitivity` added, findings, engine function names called): the keys exist only for what was asked or could be computed."""
    import epc_structures
    findings, called = [], []
    mass, source = module_mass(extras, result)
    dead = None
    if mass is not None:
        dead = epc_structures.dead_load(mass, table_modules(result, one_table), length_m=doc["results"]["geometry"]["length_m"], racking_kg=extras.get("racking_kg"))
        dead = dict(dead, mass_source=source)
        called.append("epc_structures.dead_load")
    findings.append(_dead_load_finding(dead, first_number, run_id, slug))
    out = dict(doc, dead_load=dead)
    if extras.get("cp_sensitivity"):
        wind = doc["results"]["wind"]
        out["sensitivity"] = epc_structures.force_sensitivity(wind.get("qp_pa", wind.get("q_pa")), doc["results"]["geometry"], extras["cp_sensitivity"])
        called.append("epc_structures.force_sensitivity")
    return out, findings, called
