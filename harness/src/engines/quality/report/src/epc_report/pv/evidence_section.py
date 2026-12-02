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


class _Codes:
    """The codes of one trace, numbered per kind in order of first use, and what each code stands for."""

    def __init__(self):
        self.kinds = {k: {} for k in ORDER}
        self.items: Dict[str, Dict[str, Any]] = {}

    def code(self, kind: str, key: str, text: Any, cid: str) -> str:
        code = self.kinds[kind].setdefault(key, f"{kind}-{len(self.kinds[kind]) + 1:02d}")
        item = self.items.setdefault(code, {"kind": kind, "text": text, "used_by": []})
        if cid not in item["used_by"]:
            item["used_by"].append(cid)
        return code


def _norm_codes(entry, trace, codes, cid):
    by_id = {r["id"]: r for r in trace.get("norm_records") or []}
    return [codes.code("N", rid, {"id": rid, "title": by_id[rid].get("title"), "status": by_id[rid].get("status")}, cid) for rid in _matching_norm(entry.get("norm", []), trace.get("norm_records") or [])]


def _source_codes(entry, codes, cid):
    return [codes.code("S", source["en"], source, cid) for source in entry.get("sources", [])]


def _drawing_codes(entry, trace, codes, cid):
    by_name = {d["name"]: d for d in trace.get("drawings") or []}
    return [codes.code("D", name, {"title": by_name[name].get("title"), "name": name}, cid) for name in _matching_drawings(entry.get("drawings", []), trace.get("drawings") or [])]


def _assumption_codes(entry, trace, codes, cid):
    by_id = {f["id"]: f for f in trace.get("findings") or []}
    return [codes.code("A", fid, {"id": fid, "field": by_id[fid].get("field"), "value": by_id[fid].get("value")}, cid) for fid in _matching_findings(entry.get("assumptions", []), trace.get("findings") or [])]


def links(present: List[str], trace: Dict[str, Any]) -> Dict[str, Any]:
    """{"calc": {C-id: {"name", "N": [...], "S": [...], "D": [...], "A": [...], "E": []}}, "items": {code: {"kind", "text", "used_by": [C-ids]}}}: the codes are numbered in order of first use, per kind."""
    catalogue, codes, calc = trace.get("catalogue") or {}, _Codes(), {}
    for cid in present:
        entry = catalogue.get(cid)
        if entry is None:
            continue
        calc[cid] = {"name": entry["name"], "N": _norm_codes(entry, trace, codes, cid), "S": _source_codes(entry, codes, cid), "D": _drawing_codes(entry, trace, codes, cid),
                     "A": _assumption_codes(entry, trace, codes, cid), "E": list(entry.get("evidence") or [])}
    return {"calc": calc, "items": codes.items}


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


COMBINED = {
    "title": {"en": "Traceability index of the package", "es": "Índice de trazabilidad del paquete"},
    "forward": {"en": "From each calculation of the package to its support", "es": "De cada cálculo del paquete a su respaldo"},
    "backward": {"en": "From each item to the calculations of the package that use it", "es": "De cada elemento a los cálculos del paquete que lo usan"},
    "cols_forward": {"en": ("Calculation", "Document", "Norms", "Sources", "Drawings", "Assumptions", "Evidence"), "es": ("Cálculo", "Documento", "Normas", "Fuentes", "Láminas", "Supuestos", "Evidencia")},
}


def _combined_rows(got: Dict[str, Any], where: Dict[str, str], lang: str):
    none, to = TEXT["none"][lang], TEXT["to"][lang]
    cell = lambda codes: _runs(codes, to) if codes else none      # noqa: E731
    forward = [[f"{cid} {_text(r['name'], lang)}", where[cid], cell(r["N"]), cell(r["S"]), cell(r["D"]), cell(r["A"]), cell(r["E"])] for cid, r in got["calc"].items()]
    back = [[code, _describe(i, lang), ", ".join(i["used_by"])] for code, i in sorted(got["items"].items(), key=lambda kv: (ORDER.index(kv[1]["kind"]), kv[0]))]
    return forward, back


def combined(parts: List[Any], trace: Dict[str, Any], language: str = "en") -> Dict[str, Any]:
    """One view of the whole package for the transmittal: the calculations of every memorandum (`parts` is [(document title {en, es}, [calculation ids])]), the support of each and the way back.
    {} when there is nothing to trace. The codes are numbered across the package, so a norm record or a source used by two memoranda has one code and lists the calculations of both."""
    got = links([cid for _, ids in parts for cid in ids], trace) if trace and trace.get("catalogue") else {"calc": {}}
    if not got["calc"]:
        return {}
    lang = _lang(language)
    forward, back = _combined_rows(got, {cid: _text(title, lang) for title, ids in parts for cid in ids}, lang)
    return {"title": COMBINED["title"][lang], "forward_title": COMBINED["forward"][lang], "backward_title": COMBINED["backward"][lang], "forward_columns": list(COMBINED["cols_forward"][lang]), "forward": forward,
            "backward_columns": list(TEXT["cols_back"][lang]), "backward": back}
