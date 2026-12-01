"""The trace index of the PV calculation memorandum (PVW-101): from every calculation to what it rests on, and from every item back to the calculations that use it.

Two tables at the end of the document. The first goes forward: for each calculation (C) the norm records (N), sources (S), drawings (D), assumptions (A) and evidence items (E) it rests on. The second goes back:
for each N, S, D, A and E its description and the calculations that depend on it, so a reader can go from a number to its support and from a document or a drawing to every number that depends on it.
Nothing is calculated or invented here: the catalogue (`trace["catalogue"]`, data) says where to look, the records, findings and drawings of the run are given in `trace`, and an empty list is written as
'none linked yet', never filled. Pure function; the discipline builds `trace`.

    trace = {"catalogue": {C-id: {name, norm: [id prefixes], sources: [{en, es}], drawings: [keys], assumptions: [field prefixes], evidence: []}},
             "norm_records": [{id, title: {en, es}, status}], "findings": [{id, field, value}], "drawings": [{key, name, title: {en, es}}]}
"""
from typing import Any, Dict, List

from epc_report.core.blocks import table

TEXT = {
    "heading": {"en": "Trace index", "es": "Índice de trazabilidad"},
    "intro": {"en": "Every calculation of this memorandum, the support it rests on, and the other way round. Codes: C calculation, N norm record, S source, D drawing, A assumption of the run, E evidence of the client (photograph, measurement). A dash means that nothing is linked yet.",
              "es": "Cada cálculo de esta memoria, el respaldo en el que se apoya, y el camino inverso. Códigos: C cálculo, N registro de norma, S fuente, D lámina, A supuesto de la corrida, E evidencia del cliente (fotografía, medición). Un guion significa que todavía no hay nada vinculado."},
    "forward": {"en": "From each calculation to its support", "es": "De cada cálculo a su respaldo"},
    "backward": {"en": "From each item to the calculations that use it", "es": "De cada elemento a los cálculos que lo usan"},
    "cols_forward": {"en": ("Calculation", "Norm records", "Sources", "Drawings", "Assumptions", "Evidence"), "es": ("Cálculo", "Registros de norma", "Fuentes", "Láminas", "Supuestos", "Evidencia")},
    "cols_back": {"en": ("Code", "Item", "Used by"), "es": ("Código", "Elemento", "Usado por")},
    "none": {"en": "—", "es": "—"},
    "to": {"en": "to", "es": "a"},
    "no_evidence": {"en": "No evidence item of the client (photograph, measurement, drawing) is linked to a calculation yet: the evidence pack does not exist (PVW-92).",
                    "es": "Ningún elemento de evidencia del cliente (fotografía, medición, plano) está vinculado todavía a un cálculo: el paquete de evidencia no existe (PVW-92)."},
    "status": {"pending": {"en": "pending review", "es": "pendiente de revisión"}, "approved": {"en": "approved", "es": "aprobado"}},
}
ORDER = ("N", "S", "D", "A")


def _lang(language: str) -> str:
    return "es" if language == "es" else "en"


def _text(value, lang: str) -> str:
    return value.get(lang) or value.get("en") or "" if isinstance(value, dict) else str(value or "")


def _short(text: str, limit: int = 140) -> str:
    return text if len(text) <= limit else text[: limit - 1].rstrip() + "…"


def _matching_norm(prefixes: List[str], records: List[Dict[str, Any]]) -> List[str]:
    return sorted(r["id"] for r in records if any(r["id"].startswith(p) for p in prefixes))


def _matching_findings(prefixes: List[str], findings: List[Dict[str, Any]]) -> List[str]:
    return [f["id"] for f in findings if any(f.get("field", "").startswith(p) for p in prefixes)]


def _matching_drawings(keys: List[str], drawings: List[Dict[str, Any]]) -> List[str]:
    return [d["name"] for k in keys for d in drawings if d["name"] == k or d["name"].endswith("_" + k)]


def links(present: List[str], trace: Dict[str, Any]) -> Dict[str, Any]:
    """{"calc": {C-id: {"name", "N": [...], "S": [...], "D": [...], "A": [...], "E": []}}, "items": {code: {"kind", "text", "used_by": [C-ids]}}}: the codes are numbered in order of first use, per kind."""
    catalogue = trace.get("catalogue") or {}
    kinds: Dict[str, Dict[str, str]] = {k: {} for k in ORDER}        # per kind: key -> code
    items: Dict[str, Dict[str, Any]] = {}
    calc: Dict[str, Dict[str, Any]] = {}

    def code_of(kind: str, key: str, text: Dict[str, str], cid: str) -> str:
        code = kinds[kind].setdefault(key, f"{kind}-{len(kinds[kind]) + 1:02d}")
        item = items.setdefault(code, {"kind": kind, "text": text, "used_by": []})
        if cid not in item["used_by"]:
            item["used_by"].append(cid)
        return code

    norm_by_id = {r["id"]: r for r in trace.get("norm_records") or []}
    finding_by_id = {f["id"]: f for f in trace.get("findings") or []}
    draw_by_name = {d["name"]: d for d in trace.get("drawings") or []}
    for cid in present:
        entry = catalogue.get(cid)
        if entry is None:
            continue
        row: Dict[str, Any] = {"name": entry["name"], "N": [], "S": [], "D": [], "A": [], "E": list(entry.get("evidence") or [])}
        for rid in _matching_norm(entry.get("norm", []), trace.get("norm_records") or []):
            r = norm_by_id[rid]
            row["N"].append(code_of("N", rid, {"id": rid, "title": r.get("title"), "status": r.get("status")}, cid))
        for source in entry.get("sources", []):
            row["S"].append(code_of("S", source["en"], source, cid))
        for name in _matching_drawings(entry.get("drawings", []), trace.get("drawings") or []):
            d = draw_by_name[name]
            row["D"].append(code_of("D", name, {"title": d.get("title"), "name": name}, cid))
        for fid in _matching_findings(entry.get("assumptions", []), trace.get("findings") or []):
            f = finding_by_id[fid]
            row["A"].append(code_of("A", fid, {"id": fid, "field": f.get("field"), "value": f.get("value")}, cid))
        calc[cid] = row
    return {"calc": calc, "items": items}


def _runs(codes: List[str], word: str) -> str:
    """Codes of one kind written compactly: a run of three or more consecutive numbers is `N-01 to N-18`, the others are listed."""
    out, i = [], 0
    nums = [int(c.rsplit("-", 1)[1]) for c in codes]
    while i < len(codes):
        j = i
        while j + 1 < len(codes) and nums[j + 1] == nums[j] + 1:
            j += 1
        out.append(f"{codes[i]} {word} {codes[j]}" if j - i >= 2 else ", ".join(codes[i:j + 1]))
        i = j + 1
    return ", ".join(out)


def _describe(item: Dict[str, Any], lang: str) -> str:
    kind, t = item["kind"], item["text"]
    if kind == "N":
        status = TEXT["status"].get(t.get("status") or "", {}).get(lang) or (t.get("status") or "")
        return f"{t['id']}: {_text(t.get('title'), lang)} ({status})"
    if kind == "S":
        return _text(t, lang)
    if kind == "D":
        return f"{_text(t.get('title'), lang)} ({t['name']})"
    return f"{t['id']} {t['field']}: {_short(_text(t.get('value'), lang))}"


def blocks(present: List[str], trace: Dict[str, Any], language: str = "en") -> List[Dict[str, Any]]:
    """The blocks of the trace index; empty when the document carries no trace data."""
    if not trace or not trace.get("catalogue"):
        return []
    lang = _lang(language)
    got = links(present, trace)
    if not got["calc"]:
        return []
    none, to = TEXT["none"][lang], TEXT["to"][lang]
    cell = lambda codes: _runs(codes, to) if codes else none      # noqa: E731
    forward = [[f"{cid} {_text(r['name'], lang)}", cell(r["N"]), cell(r["S"]), cell(r["D"]), cell(r["A"]), cell(r["E"])] for cid, r in got["calc"].items()]
    back = [[code, _describe(i, lang), ", ".join(i["used_by"])] for code, i in sorted(got["items"].items(), key=lambda kv: (ORDER.index(kv[1]["kind"]), kv[0]))]
    out = [{"type": "h", "text": TEXT["heading"][lang]}, {"type": "p", "text": TEXT["intro"][lang]}, {"type": "h", "text": TEXT["forward"][lang]}, table(list(TEXT["cols_forward"][lang]), forward),
           {"type": "h", "text": TEXT["backward"][lang]}, table(list(TEXT["cols_back"][lang]), back)]
    if not any(r["E"] for r in got["calc"].values()):
        out.append({"type": "p", "text": TEXT["no_evidence"][lang]})
    return out
