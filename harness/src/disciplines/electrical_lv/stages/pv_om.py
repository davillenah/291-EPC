"""The operation and maintenance plan of the plant in stage 3 (PV-23): `engine_inputs["pv"]["om"]` -> `outputs["om_plan"]` and one finding.

Research-Derived, Pending Verification (`epc_pv/data/om_reference.json`, registered in `epc_pv/norm_register/om.json`): no primary document was read. The discipline calculates nothing; it hands the
client's intervals and exclusions to `epc_pv.om_plan`:

    "om": {"intervals_months": {"module_cleaning": 3}, "exclude": ["roof_maintenance"]}        both optional; an empty object asks for the research plan as it is

An interval the research did not give (inverter checks, module cleaning) stays empty until the client gives it. One `note` finding says the plan is research-derived and names what was not found; the texts carry
both languages in `value` (the project state schema has no `i18n` field).
"""
KEYS = ("intervals_months", "exclude")
ENGINE = "calculation/pv"
FUNCTION = "epc_pv.om_plan"
LABEL = "Research-Derived, Pending Verification"


def check(given):
    """The reasons an `om` section cannot be used (empty when it is sound)."""
    if not isinstance(given, dict):
        return ["`om` must be an object"]
    out = [f"`om.{k}`: unknown input" for k in sorted(set(given) - set(KEYS))]
    if given.get("intervals_months") is not None and not isinstance(given["intervals_months"], dict):
        out.append("`om.intervals_months` must be an object {task: months}")
    if given.get("exclude") is not None and not (isinstance(given["exclude"], list) and all(isinstance(t, str) for t in given["exclude"])):
        out.append("`om.exclude` must be a list of task names")
    return out


def _finding(n, run_id, slug, plan):
    missing = [t["id"] for t in plan["tasks"] if t["every_months"] is None]
    gaps = ", ".join(g["id"] for g in plan["not_found"])
    en = f"O&M plan: {len(plan['tasks'])} task(s); no interval for {', '.join(missing) or 'none'} until the client gives it. {LABEL}: no primary document was read. Not found: {gaps}."
    es = (f"Plan de O&M: {len(plan['tasks'])} tarea(s); sin intervalo para {', '.join(missing) or 'ninguna'} hasta que el cliente lo indique. {LABEL}: no se leyó ningún documento primario. "
          f"No encontrado: {gaps}.")
    return {"id": f"F-{n:04d}", "run_id": run_id, "verifier": "calc-check", "severity": "note", "document": slug, "field": "om/plan", "value": {"en": en, "es": es},
            "expected": "intervals confirmed with the maker's manuals, the contract and the standard", "clause": "PV-23: research-derived, pending verification",
            "action": "Replace the research intervals with the manuals and the contract; give the intervals that are missing / Reemplace los intervalos de la investigación con los manuales y el contrato; indique los que faltan.",
            "evidence": [f"engine {FUNCTION}", "epc_pv/data/om_reference.json"], "status": "open"}


def compute(section, run_id, slug, first_number):
    """(plan, findings, calls) of the O&M plan with `section["om"]`; (None, [], []) without the section."""
    given = section.get("om")
    if given is None:
        return None, [], []
    import epc_pv
    from disciplines.electrical_lv.stages import engine_calls as EC
    plan = epc_pv.om_plan(given.get("intervals_months"), given.get("exclude"))
    return plan, [_finding(first_number, run_id, slug, plan)], [EC.record_for(ENGINE, FUNCTION)]
