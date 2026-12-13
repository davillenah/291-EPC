"""One finding per datum the project marked Unknown (ADR-0054, tranche 1): nothing is invented in its place, the unknown is reported.

A D24 supply datum (the earthing scheme, the available short-circuit level) that is Unknown is a `major` finding: the board calculation does not run on a default, and `approve` and `issue`
are refused while it is open unless the engineer of record accepts it in writing (rule SIM-07). Any other unknown datum, structural ones included, is a `note`: it is carried to the documents
and never blocks the PV study (owner, 2026-12-02). A project of the old flow has no `definition` section and gets no finding from here.
"""
from disciplines.electrical_lv.intake.form import CRITICAL, D24_PATHS

LABELS = {f"supply.{key}": label for key, label in CRITICAL}


def unknown_findings(context):
    """The findings of the data marked Unknown in the profile's `definition` section, in the order they were listed."""
    definition = (context.profile or {}).get("definition") or {}
    run_id, findings = context.pipeline_run_id, []
    for n, path in enumerate(definition.get("unknown") or [], start=1):
        d24 = path in D24_PATHS
        label = LABELS.get(path, path)
        findings.append({
            "id": f"F-{n:04d}", "run_id": run_id, "verifier": "input-verifier", "severity": "major" if d24 else "note",
            "document": "intake", "field": f"definition/unknown/{path}", "value": None,
            "expected": "a value supplied by a person, from the project data (never a default)" if d24 else "to be obtained; the documents say it is unknown",
            "clause": "ADR-0054 (D24 amended)" if d24 else "ADR-0054 (Unknown)",
            "action": (f"Obtain {label} and give it in the form; the board calculation is not run without it. / Obtenga {label} y cárguelo en el formulario; el cálculo del tablero no se ejecuta sin este dato."
                       if d24 else f"Obtain {label} when it is available and give it in the form. / Obtenga {label} cuando esté disponible y cárguelo en el formulario."),
            "evidence": [f"definition.unknown lists {path}"], "status": "open",
        })
    return findings + _storage_findings(definition, run_id, len(findings))


def _storage_findings(definition, run_id, before):
    """A plant without (or with partial) grid is studied without its storage: a `major` finding says so."""
    need = definition.get("storage_need")
    if definition.get("connection_type") not in ("off_grid", "hybrid") or not need:
        return []
    return [{"id": f"F-{before + 1:04d}", "run_id": run_id, "verifier": "input-verifier", "severity": "major", "document": "intake", "field": "definition/storage", "value": None,
             "expected": "batteries, charger and off-grid equipment sized for the declared consumption",
             "clause": "ADR-0054 (connection type)",
             "action": "Only the solar array is studied; batteries and off-grid equipment are not sized. / Solo se estudia el generador solar; las baterías y los equipos sin red no se dimensionan.",
             "evidence": [f"definition.connection_type is {definition['connection_type']}", f"definition.storage_need: {need}"], "status": "open"}]
