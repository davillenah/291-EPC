"""The earthing of the plant in stage 3 (PV-17): `engine_inputs["pv"]["earthing"]` -> `outputs["earthing"]` and its findings.

Research-Derived, Pending Verification (`epc_pv/data/earthing_reference.json`, registered in `epc_pv/norm_register/earthing.json`): every source is secondary. The discipline calculates
nothing; it hands the material and the lightning protection to `epc_pv.bonding_conductor`:

    "earthing": {"material": "copper", "lightning_protection": false}        both optional (copper, no lightning protection); an empty object asks for the minimum section

The row gives the minimum section of the frame bonding conductor (None when no source gave one). One `note` finding carries the section and one carries the research findings on the DC side
earthing and the bonding of frames, which the harness does not decide. The texts carry both languages in `value` (the project state schema has no `i18n` field).
"""
KEYS = ("material", "lightning_protection")
ENGINE = "calculation/pv"
FUNCTION = "epc_pv.bonding_conductor"
LABEL = "Research-Derived, Pending Verification"
MATERIALS = ("copper", "aluminium", "steel")


def check(given):
    """The reasons an `earthing` section cannot be used (empty when it is sound)."""
    if not isinstance(given, dict):
        return ["`earthing` must be an object"]
    out = [f"`earthing.{k}`: unknown input" for k in sorted(set(given) - set(KEYS))]
    if given.get("material") is not None and given["material"] not in MATERIALS:
        out.append("`earthing.material` must be one of " + ", ".join(MATERIALS))
    if given.get("lightning_protection") is not None and not isinstance(given["lightning_protection"], bool):
        out.append("`earthing.lightning_protection` must be true or false")
    return out


def _finding(n, run_id, slug, field, value, expected, action, evidence):
    return {"id": f"F-{n:04d}", "run_id": run_id, "verifier": "calc-check", "severity": "note", "document": slug, "field": field, "value": value, "expected": expected,
            "clause": "PV-17: research-derived, pending verification", "action": action, "evidence": evidence, "status": "open"}


def _sentence(row):
    size = row["min_mm2"]
    en = f"Frame bonding conductor ({row['material']}): " + (f"minimum {size} mm2" if size is not None else "not sized") + f". {LABEL}."
    es = f"Conductor de equipotencialidad de marcos ({row['material']}): " + (f"mínimo {size} mm2" if size is not None else "no se dimensiona") + ". Research-Derived, Pending Verification (derivado de investigación, pendiente de verificación)."
    return {"en": en, "es": es}


def compute(section, run_id, slug, first_number):
    """(rows, findings, calls) of the earthing of the plant with `section["earthing"]`; ([], [], []) without the section."""
    given = section.get("earthing")
    if given is None:
        return [], [], []
    import epc_pv
    from disciplines.electrical_lv.stages import engine_calls as EC
    row = epc_pv.bonding_conductor(given.get("material") or "copper", bool(given.get("lightning_protection")))
    evidence = [f"engine {FUNCTION}", "epc_pv/data/earthing_reference.json"]
    texts = epc_pv.earthing_notes()
    findings = [
        _finding(first_number, run_id, slug, "earthing/bonding_conductor", _sentence(row), "values confirmed by the owner with the standard",
                 "Confirm the section with the owner and the standard / Confirme la sección con el dueño y la norma.", evidence),
        _finding(first_number + 1, run_id, slug, "earthing/notes", {"en": " ".join(t["en"] for t in texts), "es": " ".join(t["es"] for t in texts)},
                 "the DC side earthing and the bonding of frames chosen with the standard in hand",
                 "The harness does not decide these: take them from the standard and the inverter manual / El harness no decide esto: tómelo de la norma y del manual del inversor.",
                 ["epc_pv/data/earthing_reference.json (notes)"]),
    ]
    return [row], findings, [EC.record_for(ENGINE, FUNCTION)]
