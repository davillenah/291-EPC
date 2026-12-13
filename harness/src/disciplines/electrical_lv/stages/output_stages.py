"""Stage 10 (drawings) and stage 11 (documents): they call the engines that draw and write; the discipline draws and writes nothing.

Drawings are written by `epc_drawing.board_design.design` only under `context.work_dir`. The documents are the structured
documents `epc_aea90364.board_memo` produces from the same calculation (single source), plus the terminal-block list of `epc_terminal_blocks` (MIG-39b, no file) and, only when the engineer gives `engine_inputs["boq"]["allowance_pct"]`, the draft bill of quantities of `epc_boq` (MIG-39c, no file) and, only when `engine_inputs["datasheets"]["catalog_dir"]` names a catalog folder, the draft datasheets of `epc_datasheets` (MIG-39d, no file) and, only when the BOQ was produced and `engine_inputs["rfq"]` carries the commercial terms, the draft request for quotation of `epc_rfq` (MIG-39e, no file, no prices) and, whenever the context has the profile and the design basis of stage 2, the draft design-basis document of `epc_design_basis` (MIG-39f, no file; the limits are read by the engine from the calculation engines) and, right after it (it consumes it), the draft descriptive report of `epc_descriptive_report` (MIG-39g, no file); the ones whose engine does not exist
yet are listed by name as planned, never with a value.
"""
import copy
import datetime
import hashlib
import json
import re
from pathlib import Path

from disciplines.electrical_lv.norm_records import VERIFIED, read_norm_records
from disciplines.electrical_lv.stages import engine_calls as EC
from disciplines.electrical_lv.stages.base import D24_UNKNOWN, Stage, StageInputError, reason
from disciplines.electrical_lv.stages import rendering, specification, structural_status, studies
from disciplines.electrical_lv.stages.cable_list import board_diagram_assembly, cable_list_document
from disciplines.electrical_lv.stages.circuit_view import circuit_view
from disciplines.electrical_lv.stages.plan_drawings import FUNCTION as PLAN_FUNCTION, ENGINE as PLAN_ENGINE, place_on_sheets, sheet_options, write_floor_plans
from disciplines.electrical_lv.stages.mappings import ENGINE_CHAIN, PENDING_DOCUMENTS

DESIGN = "epc_drawing.board_design.design"
SAFE_NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}")
DATE_FORMAT = re.compile(r"\d{4}-\d{2}-\d{2}")
SUMMARY_KEYS = ("name", "ok", "circuits", "groups", "non_compliant", "diagrams", "log")


def sha256_of(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def list_files(root):
    """Every file under `root` as {path (posix, relative), bytes, sha256}, sorted by path."""
    root = Path(root)
    return [{"path": p.relative_to(root).as_posix(), "bytes": p.stat().st_size, "sha256": sha256_of(p)} for p in sorted(root.rglob("*"), key=lambda f: f.relative_to(root).as_posix()) if p.is_file()]


def drawing_date(context):
    """The date the engineer pinned for the drawings, `engine_inputs["drawings"]["date"]` (YYYY-MM-DD), as an ISO string; None when none was given.

    With a date the drawing engine writes it (title block, DXF times, GUIDs derived from it, workbook properties) instead of the clock and random GUIDs, so the same inputs give
    byte-identical files. Without it nothing is pinned (today's date, as always). An invalid date blocks the stage."""
    given = EC.inputs_of(context).get("drawings")
    value = given.get("date") if isinstance(given, dict) else None
    if value is None:
        return None
    if not (isinstance(value, str) and DATE_FORMAT.fullmatch(value)):
        raise StageInputError([f"engine_inputs.drawings.date: {value!r} is not an ISO date (YYYY-MM-DD)"])
    try:
        datetime.date.fromisoformat(value)
    except ValueError:
        raise StageInputError([f"engine_inputs.drawings.date: {value!r} is not a calendar date"]) from None
    return value


class DrawingsStage(Stage):
    """Stage 10: the single-line diagram of the board, drawn by the drawing engine into `<work_dir>/drawings/<board name>/out`."""

    wired = True
    wiring_task = "MIG-30c"
    diagrams = ("sld",)

    def _diagrams(self, context):
        """The diagrams to draw: the single-line diagram, plus the multi-line one on a building run or when `engine_inputs["drawings"]["diagrams"]` lists `mld`."""
        given = (EC.inputs_of(context).get("drawings") or {}).get("diagrams")
        if given is not None:
            bad = [d for d in given if d not in ("sld", "mld")] if isinstance(given, list) else [given]
            if bad:
                raise StageInputError([f"engine_inputs.drawings.diagrams: {bad!r} is not a list of sld, mld"])
            return tuple(given)
        return self.diagrams + (("mld",) if EC.inputs_of(context).get("routing") else ())

    def _target(self, context, name):
        if not context.work_dir:
            raise StageInputError(["work_dir: no work_dir was given, so the drawings have nowhere to be written"])
        if not SAFE_NAME.fullmatch(str(name)):
            raise StageInputError([f"board name {name!r} cannot be used as a drawing file name (letters, digits, - and _ only)"])
        return Path(context.work_dir) / "drawings" / name

    def execute(self, context):
        return self._without_board(context) if EC.unavailable_fields(context) else self._with_board(context)

    def _with_board(self, context):
        from epc_drawing import board_design
        ch = EC.chain(context)
        name = ch["form"]["board"]["name"]
        target = self._target(context, name)
        summary = board_design.design(copy.deepcopy(ch["form"]), target, name, ch["criteria"], None, diagrams=self._diagrams(context), drawing_date=drawing_date(context),
                                      precomputed=(ch["data"], ch["calc"], ch["memo"]))
        calls = [EC.record_for("cad/drawing", DESIGN)]
        if not summary["ok"]:
            return self.result("failed", message=f"drawing engine: {summary['error']}", reason="engine", engine_calls=calls)
        extra = self._floor_plans(context, target, name, calls)
        extra.update(self._pv_drawings(context, target, name, calls))
        extra.update(self._model3d(context, target, name, calls))
        extra.update(self._assembly(context, ch))
        unify_dxf(target / "out", drawing_date(context))
        outputs = {"directory": f"drawings/{name}/out", "files": list_files(target / "out"), "summary": {k: copy.deepcopy(summary[k]) for k in SUMMARY_KEYS}}
        return self.result("ok", outputs=dict(outputs, **extra), engine_calls=calls)

    def _without_board(self, context):
        """The drawings that do not need the board calculation, when a D24 supply datum is Unknown or Not applicable (a project of the new flow, ADR-0054): the PV sheets, the
        plans of the routed floors and the 3D model. The single-line and multi-line diagrams of the board are not drawn: they would need the short-circuit level and the earthing scheme."""
        name = (EC.inputs_of(context).get("board") or {}).get("name") or (context.profile or {}).get("project_code")
        target = self._target(context, name)
        calls = []
        extra = self._floor_plans(context, target, name, calls)
        extra.update(self._pv_drawings(context, target, name, calls))
        extra.update(self._model3d(context, target, name, calls))
        unify_dxf(target / "out", drawing_date(context))
        files = list_files(target / "out")
        if not files:
            return self.result("not_available", message="no drawing is made without the board calculation (D24 supply data are Unknown or Not applicable, ADR-0054) and the project has no plant, plan or model to draw", reason=D24_UNKNOWN)
        outputs = {"directory": f"drawings/{name}/out", "files": files, "summary": {}, "board_diagrams": "not drawn: D24 supply data are Unknown or Not applicable"}
        return self.result("ok", outputs=dict(outputs, **extra), engine_calls=calls, message="board diagrams not drawn (D24 unknown)")

    def _assembly(self, context, ch):
        """The four-source diagram assembly of the board (see `diagram_assembler`)."""
        return {"diagram_assembly": board_diagram_assembly(ch, (context.loads or {}).get("loads") or [], self._routing(context))}

    @staticmethod
    def _routing(context):
        """The routing section of stage 3 when it ran the slice, else None."""
        res = context.results.get(3)
        return res.outputs.get("routing") if res is not None and res.status == "ok" else None

    @staticmethod
    def _pv_drawings(context, target, name, calls):
        """The PV plant sheets (layout, stringing, cabling, single-line) when stage 3 ran the photovoltaic slice with a `layout` (see `stages/pv_drawings.py`)."""
        from disciplines.electrical_lv.stages import pv_drawings
        try:
            return pv_drawings.write(context, target, name, drawing_date(context), (context.profile or {}).get("language") or "en", calls)
        except (RuntimeError, ValueError, OSError) as exc:
            raise StageInputError([f"pv drawings: {exc}"]) from exc

    @staticmethod
    def _model3d(context, target, name, calls):
        """Writes the 3D model and the detail sections of a building run when the engineer gave `engine_inputs["model3d"]` (see `stages/model3d.py`) and records the calls."""
        from disciplines.electrical_lv.stages import model3d
        outputs, used = model3d.write(EC.inputs_of(context), target / "out", name, drawing_date(context))
        calls += [EC.record_for(engine, function) for engine, function in used]
        return outputs

    @staticmethod
    def _floor_plans(context, target, name, calls):
        """Writes the plans of the routed floors when the engine inputs have a `routing` section (and records the calls) and puts each one on the IRAM sheet of the project (`<plan>_sheet.dxf`, format
        and scale from `engine_inputs["drawings"]`); {"plan_warnings": [...]} when the engines had any."""
        routing = EC.inputs_of(context).get("routing")
        if not routing:
            return {}
        try:
            fmt, scale = sheet_options(EC.inputs_of(context).get("drawings"))
        except ValueError as exc:
            raise StageInputError([reason(exc)]) from exc
        calls.append(EC.record_for(PLAN_ENGINE, PLAN_FUNCTION))
        notes, written = write_floor_plans(routing, target / "out", name)
        try:
            sheets = place_on_sheets(written, EC.titleblock_request(context, target), fmt, scale)
            used = {n: r["scale"] for n, r in sheets.items()}
            notes, written = write_floor_plans(routing, target / "out", name, used)                      # again, with the text and the symbols sized for the scale each plan is printed at
            sheets = place_on_sheets(written, EC.titleblock_request(context, target), fmt, used)
        except (RuntimeError, ValueError, OSError) as exc:
            raise StageInputError([f"plan sheets: {exc}"]) from exc
        calls.append(EC.record_for("cad/drawing", "epc_drawing.export.plan_sheet.compose"))
        return dict({"plan_sheets": {n: {"format": r["format"], "scale": r["scale"]} for n, r in sheets.items()}}, **({"plan_warnings": notes} if notes else {}))


def unify_dxf(folder, stamp_date=None):
    """One layer naming and one typeface in every DXF written by the stage, before their hashes are recorded (SIM-11)."""
    from epc_dxf import style_unify
    for path in sorted(Path(folder).glob("*.dxf")):
        style_unify.unify(path, stamp_date)


TERMINAL_LIST = "epc_terminal_blocks.build_terminal_list"
TERMINAL_ENGINE = "quality/terminal_blocks"


def terminal_circuits(ch):
    """The terminal-list input of each circuit, selected from the engine result of stages 6 and 8 (no arithmetic)."""
    return [{"tag": v["tag"], "phases": v["phases"], "s_mm2": v["s_mm2"], "pe_mm2": v["pe_mm2"], "neutral_mm2": v["neutral_mm2"], "description": v["description"],
             "device": v["device"], "in_a": v["in_a"]} for v in circuit_view(ch).values()]


CABLE_LIST_PENDING_NAME = "cable list"
SPECIFICATION_PENDING_NAME = "specification"

BOQ_BUILD = "epc_boq.build_boq"
BOQ_ENGINE = "procurement/boq"
BOQ_PENDING_NAME = "BOQ"
NO_ALLOWANCE = "no_allowance_pct"


def boq_circuits(ch):
    """The bill-of-quantities input of each circuit, selected from the engine result of stages 6 and 8 (no arithmetic). The first element of the device chain is the protective device."""
    return [{"tag": v["tag"], "phases": v["phases"], "s_mm2": v["s_mm2"], "neutral_mm2": v["neutral_mm2"], "pe_mm2": v["pe_mm2"], "length_m": v["length_m"],
             "material": v["material"], "insulation": v["insulation"], "device_kind": v["device_kind"], "in_a": v["in_a"], "poles": v["poles"],
             "breaking_capacity_ka": v["icu_ka"]} for v in circuit_view(ch).values()]


def pv_equipment(context):
    """The photovoltaic equipment lines of the BOQ (modules, strings, inverters per array, as stage 3 counted them); None when the run has no plant."""
    res = context.results.get(3)
    pv = res.outputs.get("pv") if res is not None and res.status == "ok" else None
    arrays = (pv or {}).get("arrays")
    if not arrays:
        return None
    out = []
    for a in arrays:
        st = a["strings"]
        out += [{"description": f"PV module, array {a['id']}", "unit": "un", "quantity": a["modules"], "source": [a["id"]]},
                {"description": f"PV string of {st['n_series']} modules in series, array {a['id']}", "unit": "un", "quantity": st["strings"], "source": [a["id"]]},
                {"description": f"PV inverter, array {a['id']}", "unit": "un", "quantity": a["inverters"], "source": [a["id"]]}]
    out += pv_cable_equipment(pv)
    return out


def pv_cable_equipment(pv):
    """The DC string cable lines of the BOQ (PV-20, research-derived, pending verification): one line per array whose cable was sized by stage 3; the length is the engine's (`epc_pv.dc_cable_total_m`)."""
    import epc_pv
    strings = {a["id"]: a["strings"]["strings"] for a in pv.get("arrays") or []}
    return [{"description": f"PV string cable {c['section_mm2']} mm2 copper, array {c['array']} (Research-Derived, Pending Verification)", "unit": "m",
             "quantity": epc_pv.dc_cable_total_m(strings[c["array"]], c["length_m"]), "source": [c["array"]]} for c in pv.get("dc_cables") or [] if c.get("ok") and c["array"] in strings]


def tray_equipment(context):
    """The tray-system lines of the BOQ (trays by model, fittings, supports and the rod they need) from the take-off of the 3D model of stage 10, as it counted them; None without a model."""
    res = context.results.get(10)
    take = res.outputs.get("takeoff") if res is not None and res.status == "ok" else None
    if not take:
        return None
    out = [{"description": f"Tray {r['model'] or r['layer']} {r['size']}", "unit": "m", "quantity": r["length_m"], "source": [r["layer"]], "category": "tray_system"} for r in take.get("straights", [])]
    out += [{"description": f"Tray fitting {r['model'] or r['type']} {r['size']}", "unit": "un", "quantity": r["count"], "source": [r["layer"]], "category": "tray_system"} for r in take.get("fittings", [])]
    out += [{"description": f"Tray support {r['type']} {r['size']}", "unit": "un", "quantity": r["count"], "source": [r["layer"]], "category": "tray_system"} for r in take.get("supports", [])]
    return out or None


def boq_equipment(context):
    """All the equipment lines of the BOQ: the plant's and the tray system's; None when there are none."""
    return (pv_equipment(context) or []) + (tray_equipment(context) or []) or None


def boq_allowance(context):
    """The wastage percentage the engineer gave, or None: it is never defaulted."""
    given = EC.inputs_of(context).get("boq")
    return given.get("allowance_pct") if isinstance(given, dict) else None


DATASHEETS_BUILD = "epc_datasheets.build_datasheets"
DATASHEETS_ENGINE = "procurement/datasheets"
DATASHEETS_PENDING_NAME = "datasheets"
NO_CATALOG_DIR = "no_catalog_dir"


REPO_CATALOGS = Path(__file__).resolve().parents[4] / "catalogs"


def catalog_path(given):
    """The catalog folder as given; a relative name that is not a folder from the working directory is looked up in the repository `catalogs/` folder (T-06)."""
    path = Path(given)
    if path.is_absolute() or path.is_dir():
        return str(path)
    repo = REPO_CATALOGS / path
    return str(repo) if repo.is_dir() else str(path)


def datasheets_inputs(context):
    """The explicit datasheets input `{"catalog_dir", "voltage_v"?}` the engineer gave, or None: the stage never searches the repository for a catalog."""
    given = EC.inputs_of(context).get("datasheets")
    return given if isinstance(given, dict) and given.get("catalog_dir") else None


RFQ_BUILD = "epc_rfq.build_rfq"
RFQ_ENGINE = "procurement/rfq"
RFQ_PENDING_NAME = "RFQ"
NO_BOQ = "no_boq"
NO_RFQ_TERMS = "no_rfq_terms"
RFQ_OPTIONAL = ("payment_terms", "notes", "requestable_categories")
RFQ_KEYS = ("suppliers", "currency", "response_deadline", "delivery_site", "validity_days") + RFQ_OPTIONAL


def rfq_inputs(context):
    """The explicit commercial terms `engine_inputs["rfq"]` the engineer gave, or None when nothing was given. A non-empty object is passed to the engine as it is: it
    names every missing required field (the stage is then blocked); the stage never defaults a commercial value."""
    given = EC.inputs_of(context).get("rfq")
    return given if isinstance(given, dict) and given else None


DESIGN_BASIS_BUILD = "epc_design_basis.build_design_basis_document"
DESIGN_BASIS_ENGINE = "quality/design_basis"
DESIGN_BASIS_PENDING_NAME = "design basis"
NO_DESIGN_BASIS = "no_design_basis"
NO_BOARD = "D24 supply data are Unknown or Not applicable: the board calculation is not run, so this document is not made (ADR-0054)"


DESCRIPTIVE_BUILD = "epc_descriptive_report.build_descriptive_report"
DESCRIPTIVE_ENGINE = "quality/descriptive_report"
DESCRIPTIVE_PENDING_NAME = "descriptive report"


def report_circuits(ch):
    """The descriptive-report input of each circuit: the bill-of-quantities fields plus the load kind and the description, selected from the engine result (no arithmetic)."""
    return [dict(row, kind=ch["kinds"].get(row["tag"]), description=ch["calc"]["detalle"][row["tag"]].get("descripcion")) for row in boq_circuits(ch)]


def unreviewed_norm_records(context, calls):
    """Number of norm records not verified among those of the engines called so far in this run (the count the manifest of stage 12 lists; read only)."""
    previous = [c for number in sorted(context.results) for c in context.results[number].engine_calls]
    records = read_norm_records(sorted({c["function"].split(".")[0] for c in previous + calls}))
    return sum(1 for r in records if r["review_status"] != VERIFIED)


def document_entry(name, document):
    """A document of the outputs: its name, the SHA-256 of its canonical JSON (the convention of the memo documents) and the structure (no file)."""
    return {"name": name, "sha256": hashlib.sha256(json.dumps(document, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest(), "document": document}


PV_TEXT_DOCUMENTS = ("pv_calc_memo", "pv_summary", "pv_descriptive_report", "pv_savings_memo", "pv_economic_memo", "pv_savings_descriptive", "pv_economic_descriptive")


def cls_trace(context):
    """The data of the trace index of the PV memorandum: the catalogue of support, the norm records, the findings of stage 3 and the PV sheets of stage 10 with their plain titles."""
    import json
    from disciplines.electrical_lv.stages import evidence, rendering
    return evidence.trace_for(context, json.loads(rendering.DELIVERABLE_INDEX.read_text(encoding="utf-8"))["entries"])


class DocumentsStage(Stage):
    """Stage 11: calculation memo and project summary from the engine, the terminal-block list (MIG-39b); the other documents are reported as planned."""

    wired = True
    wiring_task = "MIG-30c"
    calls = ("epc_aea90364.board_memo.memoria_doc", "epc_aea90364.board_memo.sintesis_doc")

    @staticmethod
    def boq(ch, allowance, terminal_totals, equipment=None):
        import epc_boq
        try:
            return epc_boq.build_boq(ch["form"]["board"]["name"], boq_circuits(ch), allowance_pct=allowance, terminal_totals=terminal_totals, equipment=equipment)
        except ValueError as exc:
            raise StageInputError([f"bill of quantities: {exc}"]) from exc

    @staticmethod
    def datasheets(ch, given):
        """The datasheet records: the catalog is read through `epc_datasheets.load_catalog_dir` from the folder the engineer gave (nothing else is read)."""
        import epc_datasheets
        try:
            catalog = epc_datasheets.load_catalog_dir(catalog_path(given["catalog_dir"]))
            requirements = epc_datasheets.requirements_from_circuits(boq_circuits(ch), given.get("voltage_v"))
            return epc_datasheets.build_datasheets(ch["form"]["board"]["name"], requirements, catalog)
        except ValueError as exc:
            raise StageInputError([f"datasheets: {exc}"]) from exc

    @staticmethod
    def rfq(ch, given, docs):
        """The draft request for quotation from the bill of quantities (and the datasheets when produced) and the engineer's terms."""
        import epc_rfq
        unknown = sorted(set(given) - set(RFQ_KEYS))
        try:
            if unknown:
                raise ValueError(f"unknown input(s) {', '.join(unknown)}")
            return epc_rfq.build_rfq(ch["form"]["board"]["name"], docs["boq"], datasheets=docs.get("datasheets"), **given)
        except ValueError as exc:
            raise StageInputError([f"rfq: {exc}"]) from exc

    def rfq_document(self, context, ch, docs, calls, pending):
        """Adds the request for quotation only when the BOQ was produced in this run AND the terms were given; otherwise `RFQ` stays pending with a reason."""
        given = rfq_inputs(context)
        reason = NO_BOQ if "boq" not in docs else NO_RFQ_TERMS if given is None else None
        if reason:
            return [dict(p, reason=reason) if p["name"] == RFQ_PENDING_NAME else p for p in pending]
        docs["rfq"] = self.rfq(ch, given, docs)
        calls.append(EC.record_for(RFQ_ENGINE, RFQ_BUILD))
        return [p for p in pending if p["name"] != RFQ_PENDING_NAME]

    def optional_documents(self, context, ch, terminals, docs, calls, pending):
        """Adds the bill of quantities, the datasheets and the request for quotation when their explicit inputs are given; returns the pending list (a reason where an input is missing)."""
        allowance = boq_allowance(context)
        if allowance is None:
            pending = [dict(p, reason=NO_ALLOWANCE) if p["name"] == BOQ_PENDING_NAME else p for p in pending]
        else:
            docs["boq"] = self.boq(ch, allowance, terminals["totals"], boq_equipment(context))
            pending = [p for p in pending if p["name"] != BOQ_PENDING_NAME]
            calls.append(EC.record_for(BOQ_ENGINE, BOQ_BUILD))
        given = datasheets_inputs(context)
        if given is None:
            pending = [dict(p, reason=NO_CATALOG_DIR) if p["name"] == DATASHEETS_PENDING_NAME else p for p in pending]
        else:
            docs["datasheets"] = self.datasheets(ch, given)
            calls.append(EC.record_for(DATASHEETS_ENGINE, DATASHEETS_BUILD))
            pending = [p for p in pending if p["name"] != DATASHEETS_PENDING_NAME]
        return self.rfq_document(context, ch, docs, calls, pending)

    @staticmethod
    def design_basis(context):
        """The design-basis document from the same inputs as stage 2 (profile, criteria, assumptions, requirements); the limits are read by the engine from the calculation engines."""
        import epc_design_basis
        try:
            return epc_design_basis.build_design_basis_document(context.profile, criteria=context.criteria, assumptions=context.assumptions, requirements=context.requirements)
        except ValueError as exc:
            raise StageInputError([f"design basis: {exc}"]) from exc

    def design_basis_document(self, context, docs, calls, pending):
        """Adds the design basis when the context has a profile and the design basis of stage 2; otherwise it is listed as pending with a reason."""
        if context.profile is None or context.design_basis is None:
            return pending + [{"name": DESIGN_BASIS_PENDING_NAME, "status": "planned", "reason": NO_DESIGN_BASIS}]
        docs["design_basis"] = self.design_basis(context)
        calls.append(EC.record_for(DESIGN_BASIS_ENGINE, DESIGN_BASIS_BUILD))
        return pending

    @staticmethod
    def descriptive_report(context, ch, terminals, docs, calls, pending):
        """The descriptive report from the design basis and the circuit summary, with the terminal totals, the BOQ and the state of the run so far."""
        import epc_descriptive_report
        try:
            return epc_descriptive_report.build_descriptive_report(
                docs["design_basis"], report_circuits(ch), terminals=terminals, boq=docs.get("boq"),
                pending_documents=[p for p in pending if p["name"] != DESCRIPTIVE_PENDING_NAME], unreviewed_norm_records=unreviewed_norm_records(context, calls))
        except ValueError as exc:
            raise StageInputError([f"descriptive report: {exc}"]) from exc

    def descriptive_report_document(self, context, ch, terminals, docs, calls, pending):
        """Adds the descriptive report after the design basis (it consumes it); without the design basis it stays pending with a reason."""
        if "design_basis" not in docs:
            return [dict(p, reason=NO_DESIGN_BASIS) if p["name"] == DESCRIPTIVE_PENDING_NAME else p for p in pending]
        docs["descriptive_report"] = self.descriptive_report(context, ch, terminals, docs, calls, pending)
        calls.append(EC.record_for(DESCRIPTIVE_ENGINE, DESCRIPTIVE_BUILD))
        return [p for p in pending if p["name"] != DESCRIPTIVE_PENDING_NAME]

    @staticmethod
    def lighting_study(context):
        """{"lighting_study": document} from stage 3 (the engine result as it is, draft); empty when stage 3 did not run the lighting slice."""
        res = context.results.get(3)
        result = (res.outputs.get("lighting") if res is not None and res.status == "ok" else None)
        if result is None:
            return {}
        return {"lighting_study": {"document": "lighting_study", "status": "draft", "engine": copy.deepcopy(result["engine"]), "result": copy.deepcopy(result)}}

    @staticmethod
    def structure_documents(context):
        """{"wind_memorandum": document, "lightning_memorandum": document} of the PV structure when stage 3 produced them (research-derived, pending verification); empty otherwise."""
        res = context.results.get(3)
        pv = res.outputs.get("pv") if res is not None and res.status == "ok" else None
        out = {}
        for name, engine, function in (("wind_memorandum", "calculation/structures", "epc_structures.wind_memorandum"), ("lightning_memorandum", "calculation/lightning", "epc_lightning.lightning_memorandum")):
            if (pv or {}).get(name):
                record = EC.record_for(engine, function)
                out[name] = {"document": name, "status": "draft", "engine": {"name": record["engine"], "version": record["version"]}, "result": copy.deepcopy(pv[name])}
        trace = cls_trace(context) if out else None
        return {n: dict(d, trace=trace) for n, d in out.items()} if trace is not None else out        # the trace index (PVW-101) closes each memorandum

    @staticmethod
    def pv_study(context):
        """{"pv_yield_study" and the seven PV text documents: document} from stage 3 (the engine result as it is, draft; the memorandum and the summary also carry the input of the engine and the problem the person gave in the `pv` section); empty when stage 3 did not run the photovoltaic slice."""
        res = context.results.get(3)
        result = (res.outputs.get("pv") if res is not None and res.status == "ok" else None)
        if result is None:
            return {}
        record = EC.record_for("calculation/pv", "epc_pv.run")
        engine = {"name": record["function"].split(".")[0], "version": record["version"]}
        inputs = copy.deepcopy(result.get("inputs_used") or {})                    # what the engine ran with (the module and the inverter it chose), not the template the person gave
        problem = ((context.engine_inputs or {}).get("pv") or {}).get("problem")
        base = {"status": "draft", "engine": engine, "result": copy.deepcopy(result)}
        docs = {"pv_yield_study": dict(base, document="pv_yield_study"), **{n: dict(base, document=n, inputs=inputs, problem=problem) for n in PV_TEXT_DOCUMENTS}}
        trace = cls_trace(context)
        if trace is not None and "pv_calc_memo" in docs:                       # the trace index (PVW-101) is a section of the calculation memorandum
            docs["pv_calc_memo"] = dict(docs["pv_calc_memo"], trace=trace)
        return docs

    @staticmethod
    def routing(context):
        """The routing section of stage 3 when it ran the slice, else None."""
        res = context.results.get(3)
        return res.outputs.get("routing") if res is not None and res.status == "ok" else None

    def cable_list(self, context, ch, docs, pending):
        """The cable list and the draft specification, only when stage 3 routed the floors (a run without routing keeps both pending: they are made of the circuits and of the runs that carry them)."""
        routing = self.routing(context)
        if routing is None:
            return pending
        docs["cable_list"] = cable_list_document(ch, (context.loads or {}).get("loads") or [], routing)
        docs["specification"] = specification.build(context, docs)
        docs.update(studies.build(context, ch["memo"], routing))
        return [p for p in pending if p["name"] not in (CABLE_LIST_PENDING_NAME, SPECIFICATION_PENDING_NAME)]

    def _without_board(self, context):
        """The documents that do not need the board calculation, when a D24 supply datum is Unknown or Not applicable (a project of the new flow, ADR-0054): the PV studies and
        memoranda, the lighting study, the structure memoranda and the design basis. The board memorandum, the summary of the board, the terminal list, the bill of quantities, the datasheets,
        the request for quotation, the cable list and the descriptive report stay pending with the reason."""
        docs, calls = {}, []
        docs.update(self.lighting_study(context))
        docs.update(self.pv_study(context))
        docs.update(self.structure_documents(context))
        pending = [{"name": n, "status": "planned", "reason": NO_BOARD} for n in PENDING_DOCUMENTS]
        pending = self.design_basis_document(context, docs, calls, pending)
        pending = [p for p in pending if p["name"] != DESIGN_BASIS_PENDING_NAME]
        if not docs:
            return self.result("not_available", message=NO_BOARD, reason=D24_UNKNOWN)
        outputs = {"documents": [document_entry(n, d) for n, d in docs.items()], "memo_summary": {}, "pending_documents": pending}
        outputs.update(self.rendered(context, docs, calls))
        return self.result("ok", outputs=outputs, engine_calls=calls, message="board documents not made (D24 unknown)")

    def execute(self, context):
        return self._without_board(context) if EC.unavailable_fields(context) else self._with_board(context)

    def _with_board(self, context):
        import epc_terminal_blocks
        from epc_aea90364 import board_memo
        ch = EC.chain(context)
        memo = ch["memo"]
        try:
            terminals = epc_terminal_blocks.build_terminal_list(ch["form"]["board"]["name"], terminal_circuits(ch))
        except ValueError as exc:
            raise StageInputError([f"terminal-block list: {exc}"]) from exc
        docs = {"calculation_memo": board_memo.memoria_doc(memo), "project_summary": board_memo.sintesis_doc(memo), "terminal_block_list": terminals}
        calls = [EC.record_for(ENGINE_CHAIN, fn) for fn in self.calls] + [EC.record_for(TERMINAL_ENGINE, TERMINAL_LIST)]
        docs.update(self.lighting_study(context))
        docs.update(self.pv_study(context))
        docs.update(self.structure_documents(context))
        pending = [{"name": n, "status": "planned"} for n in PENDING_DOCUMENTS]
        pending = self.optional_documents(context, ch, terminals, docs, calls, pending)
        pending = self.cable_list(context, ch, docs, pending)
        pending = self.design_basis_document(context, docs, calls, pending)
        pending = self.descriptive_report_document(context, ch, terminals, docs, calls, pending)
        outputs = {"documents": [document_entry(n, d) for n, d in docs.items()], "memo_summary": copy.deepcopy(memo["resumen"]), "pending_documents": pending}
        outputs.update(self.rendered(context, docs, calls))
        return self.result("ok", outputs=outputs, engine_calls=calls)

    @staticmethod
    def rendered(context, docs, calls):
        """{"rendered": {files, not_rendered}} when the formats of the run ask for files (see `rendering.py`) and the run has a work folder; the files go under `<work_dir>/documents/`."""
        try:
            formats = rendering.formats_of(context)
        except ValueError as exc:
            raise StageInputError([reason(exc)]) from exc
        if not formats or not context.work_dir:
            return {}
        language = (context.profile or {}).get("language") or "en"
        done, used = rendering.render_all(docs, (context.profile or {}).get("project_code") or "", Path(context.work_dir) / "documents", formats, getattr(context, "mode", "production"), language,
                                          structural_status.document_block(context.profile, list(docs), "draft", language))
        calls.extend(used)
        return {"rendered": done}
