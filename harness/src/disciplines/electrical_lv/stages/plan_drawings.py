"""The floor plans of stage 10: for each routed floor, the plan with everything (luminaires, outlets, trays, conduits, circuits) and the lighting plan (luminaires and the runs of the lighting circuits) and, when the engine gave the lux of the cells, the lux map (`luxmap`: the lighting plan over the coloured cells and lines of equal level of `lux_map.py`).

The discipline draws nothing: it hands each floor document to `epc_plan.draw_plan` (`core.process` then `dxfout.write_dxf`) (with the walls and room names of the architecture under it).
The lighting plan is the same floor with the outlets and the circuits of the receptacles taken out, and only the lines that the engine says carry a lighting circuit.
"""
import copy

from disciplines.electrical_lv.stages.routing_stage import routed_document

ENGINE = "cad/plan"
FUNCTION = "epc_plan.dxfout.write_dxf"
LIGHTING_KINDS = ("TB", "LU", "LE")


def _process(doc):
    import epc_plan.core as core
    return core.process(doc)


def _lighting_lines(design, tags):
    """Ids of the lines the engine routes the circuits `tags` over."""
    circuits = _process(routed_document(design))["circuits"]
    return {line for tag in tags for line in circuits[tag]["lines"]}


def lighting_document(design):
    """The floor document reduced to the lighting: its luminaires and board, its circuits and the lines the engine routes them over."""
    tags = {c["tag"] for c in design["wiring"]["circuits"] if c["family"].startswith("I")}
    keep = _lighting_lines(design, tags)
    doc = routed_document(design)
    doc["nodes"] = [n for n in doc["nodes"] if n["kind"] in LIGHTING_KINDS]
    doc["circuits"] = [c for c in doc["circuits"] if c["tag"] in tags]
    doc["lines"] = [ln for ln in doc.get("lines", []) if ln["id"] in keep]
    return doc


def write_floor_plans(routing, out_dir, board, scales=None):
    """Writes `<board>_plan_<floor>.dxf` and `<board>_lighting_<floor>.dxf` for every floor of the routing section; returns the warnings of the engine.
    `scales` ({plan name: N of 1:N}): the scale each plan will be printed at, so its text and symbols are sized for it (see `epc_plan.dxfout.write_dxf`)."""
    from epc_plan import PlanInput, draw_plan
    warnings, written = [], {}
    for floor, design in sorted(routing.items()):
        backdrop = copy.deepcopy(design.get("backdrop"))
        luxmap = design.get("luxmap")
        drawn = [("plan", routed_document(design), None), ("lighting", lighting_document(design), None)] + ([("luxmap", lighting_document(design), luxmap)] if luxmap else [])
        for stem, doc, lux in drawn:
            path = out_dir / f"{board}_{stem}_{floor}.dxf"
            name = f"{board}_{stem}_{floor}"
            _, drawn_warnings = draw_plan(PlanInput(document=doc, backdrop=backdrop, paper_scale=(scales or {}).get(name), luxmap=lux), path)
            warnings += [f"{floor}: {w}" for w in drawn_warnings]
            written[name] = path
    return warnings, written


SHEET_FORMATS = ("A0", "A1", "A2", "A3", "A4")


def sheet_options(given):
    """The format and the scale of the plan sheets from `engine_inputs["drawings"]` (`sheet_format`, `paper_scale`): None for both when not given (the engine takes A1 and the largest scale that fits)."""
    given = given or {}
    fmt, scale = given.get("sheet_format"), given.get("paper_scale")
    if fmt is not None and fmt not in SHEET_FORMATS:
        raise ValueError(f"engine_inputs.drawings.sheet_format: {fmt!r} is not one of {', '.join(SHEET_FORMATS)}")
    if scale is not None and (isinstance(scale, bool) or not isinstance(scale, int) or scale <= 0):
        raise ValueError(f"engine_inputs.drawings.paper_scale: {scale!r} is not a whole number (the N of 1:N)")
    return fmt or "A1", scale


def place_on_sheets(plans, request, fmt, scale):
    """Puts each plan DXF of `plans` ({name: path}) on the IRAM sheet of the project (`epc_drawing.export.plan_sheet.compose`, with `request`, the title block request of stage 10 as data) as `<plan>_sheet.dxf`; returns {name: result}."""
    from epc_drawing.export import plan_sheet
    asked = lambda name: scale.get(name) if isinstance(scale, dict) else scale                                        # noqa: E731 - one scale for all, or one for each plan
    return {name: plan_sheet.compose(path, request, path.with_name(path.stem + "_sheet.dxf"), fmt, asked(name), name) for name, path in sorted(plans.items())}


# SIM-13 (P4): a plan that fills less than this share of the free area of its sheet gets an informational note. 40 % is a presentation heuristic of the harness (a design default, not a norm
# value): the measured 14 x 10 m house uses 61 % and the plans of about 17 to 26 m on A1 use 24 to 43 % (docs/governance/SIM_13_MEASUREMENT_REPORT.md). The note changes no drawing, scale or file.
LOW_SHEET_USE_PCT = 40.0
LOW_USE_ACTION = ("Informational only. The plan fills little of its sheet: set `engine_inputs.drawings.sheet_format` to a smaller format or `paper_scale` to a larger drawing if the sheet should be fuller; nothing was changed.",
                  "Solo informativo. El plano ocupa poco de su lamina: indique `engine_inputs.drawings.sheet_format` con un formato menor o `paper_scale` con un dibujo mas grande si la lamina debe quedar mas llena; no se cambio nada.")


def low_use_findings(sheets, run_id, first_number):
    """Informational `note` findings, one per sheet whose `use_pct` is below `LOW_SHEET_USE_PCT` ({sheet name: {"format", "scale", "use_pct"}}); never changes a sheet."""
    out = []
    for name, sheet in sorted(sheets.items()):
        use = sheet.get("use_pct")
        if use is None or use >= LOW_SHEET_USE_PCT:
            continue
        out.append({"id": f"F-{first_number + len(out):04d}", "run_id": run_id, "verifier": "format-check", "severity": "note", "document": name, "field": "sheet use",
                    "value": f"{use} % of the free area on {sheet['format']} at 1:{sheet['scale']}", "expected": f"at least {LOW_SHEET_USE_PCT:g} % (presentation heuristic, not a norm)",
                    "clause": "SIM-13 (informational)", "action": f"{LOW_USE_ACTION[0]} / ES: {LOW_USE_ACTION[1]}", "evidence": [f"{name}: {use} %"], "status": "open"})
    return out
