"""The data the trace index of the PV calculation memorandum needs (PVW-101): the catalogue of what each calculation rests on, the norm records of the PV engine with their review state, the findings of
stage 3 (the assumptions of the run) and the drawings stage 10 wrote, with their plain titles.

The discipline only gathers: `epc_report.pv.evidence_section` makes the index. The catalogue is data (`config/evidence_catalogue.json`); the norm records are read from the register files of the engine package.
"""
import json
from pathlib import Path

EVIDENCE_CATALOGUE = Path(__file__).resolve().parents[4] / "config" / "evidence_catalogue.json"


def catalogue():
    return json.loads(EVIDENCE_CATALOGUE.read_text(encoding="utf-8"))["calculations"]


def _register_dirs():
    """The norm register folders of the engines whose calculations the memoranda trace: the PV engine, the structures engine and the lightning engine."""
    import epc_lightning
    import epc_pv
    import epc_structures
    return [Path(m.__file__).resolve().parent / "norm_register" for m in (epc_pv, epc_structures, epc_lightning)]


def norm_records():
    """[{id, title, status}] of every record of the norm registers of the PV, structures and lightning engines (`<engine>/norm_register/*.json`)."""
    out = []
    for folder in _register_dirs():
        for f in sorted(folder.glob("*.json")):
            out += [{"id": r["id"], "title": r.get("title"), "status": r.get("status")} for r in json.loads(f.read_text(encoding="utf-8")).get("records", [])]
    return out


def findings_of(res):
    """[{id, field, value}] of the findings of a stage result (the assumptions and notes of the run)."""
    return [{"id": f["id"], "field": f.get("field", ""), "value": f.get("value")} for f in (getattr(res, "findings", None) or [])]


def drawings_of(context, deliverable_catalogue):
    """[{name, title}] of the PV sheets of stage 10 with the plain title of the deliverables index."""
    from epc_report.core import deliverables_index as D
    res = context.results.get(10)
    sheets = (res.outputs.get("pv_sheets") if res is not None and res.status == "ok" else None) or {}
    out = []
    for name in sorted(sheets):
        entry = D.entry_for(name, deliverable_catalogue)
        out.append({"name": name, "title": entry["title"] if entry else {"en": name, "es": name}})
    return out


def trace_for(context, deliverable_catalogue):
    """The `trace` of the PV calculation memorandum, or None when stage 3 did not run."""
    res = context.results.get(3)
    if res is None or res.status != "ok":
        return None
    return {"catalogue": catalogue(), "norm_records": norm_records(), "findings": findings_of(res), "drawings": drawings_of(context, deliverable_catalogue)}


def package_trace(context, deliverable_catalogue, language="en"):
    """The combined traceability index of the package for the transmittal cover: the calculations of the PV, wind and lightning memoranda that stage 3 produced, or {} when it did not run."""
    from epc_report.pv import calc_memo, evidence_section, lightning_memo, wind_memo
    from epc_report.pv.texts import tr
    trace = trace_for(context, deliverable_catalogue)
    pv = context.results[3].outputs.get("pv") if trace is not None else None
    if not pv:
        return {}
    parts = [({"en": tr("en", "memo_title"), "es": tr("es", "memo_title")}, calc_memo._present(pv))]
    if pv.get("wind_memorandum"):
        parts.append(({"en": wind_memo.T["title"][0], "es": wind_memo.T["title"][1]}, wind_memo.present(pv["wind_memorandum"])))
    if pv.get("lightning_memorandum"):
        parts.append(({"en": lightning_memo.T["title"][0], "es": lightning_memo.T["title"][1]}, lightning_memo.present(pv["lightning_memorandum"])))
    return evidence_section.combined(parts, trace, language)
