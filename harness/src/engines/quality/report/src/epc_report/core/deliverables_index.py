"""The deliverables index of a transmittal (PVW-112): for every issued file, a plain-language title, what it shows, where it was calculated and which stage rendered it, its folder and format.

A pure function: the files and the catalogue are arguments (the discipline reads `config/deliverable_index.json`), the answer is data for the cover of the transmittal. A file the catalogue does not
describe is listed with an explicit line saying so (never skipped, never guessed) and counted in `missing`, so a gap in the catalogue shows in the index and in a test.

A catalogue entry: `{"match": "pv_layout_sheet", "where": "suffix", "prefix" or "contains", "title": {en, es}, "shows": {en, es}, "calculated": {en, es}, "rendered": {en, es}}`. The name of a file is the name
of its manifest line; a trailing format token (`_pdf`, `_docx`, `_dxf`, `_step`...) is dropped before matching, the longest match wins.
"""
import re
from typing import Any, Dict, List

LANGUAGES = ("en", "es")
FORMAT_TOKEN = re.compile(r"_(pdf|docx|xlsx|dxf|dwg|step|stp|sc|json|svg)$", re.I)
TEXT = {"columns": {"en": ("No", "Deliverable", "What it shows", "Calculated in / rendered by", "File"), "es": ("N.º", "Entregable", "Qué muestra", "Calculado en / generado por", "Archivo")},
        "heading": {"en": "DELIVERABLES INDEX", "es": "ÍNDICE DE ENTREGABLES"},
        "files_heading": {"en": "FILES AND CHECK VALUES (SHA-256)", "es": "ARCHIVOS Y VALORES DE CONTROL (SHA-256)"},
        "unknown_title": {"en": "(not described yet)", "es": "(sin descripción todavía)"},
        "unknown_shows": {"en": "The catalogue of deliverables has no description for this file.", "es": "El catálogo de entregables no tiene descripción para este archivo."},
        "unknown_trace": {"en": "not recorded", "es": "sin registro"},
        "calculated": {"en": "calculated in", "es": "calculado en"}, "rendered": {"en": "rendered by", "es": "generado por"}}


def _lang(language: str) -> str:
    return "es" if language == "es" else "en"


def _key(name: str) -> str:
    """The name of a manifest line without its format token."""
    return FORMAT_TOKEN.sub("", name or "")


def _score(entry: Dict[str, Any], key: str) -> int:
    """The length of the match of `entry` on `key`, or 0 when it does not match (`where`: `suffix` (default), `prefix` or `contains`)."""
    token, where = entry["match"], entry.get("where", "suffix")
    if where == "prefix":
        hit = key.startswith(token)
    elif where == "contains":
        hit = token in key
    else:
        hit = key == token or key.endswith("_" + token)
    return len(token) if hit else 0


def entry_for(name: str, catalogue: List[Dict[str, Any]]):
    """The catalogue entry that describes the file `name` (the longest match, on the name as it is and without its format token), or None."""
    best = max(((_score(e, key), i) for i, e in enumerate(catalogue) for key in (name or "", _key(name))), key=lambda t: t[0], default=(0, 0))
    return catalogue[best[1]] if best[0] else None


def _fmt(path: str) -> str:
    return (path.rsplit(".", 1)[-1].upper() if path and "." in path else "").strip()


def rows(files: List[Dict[str, Any]], catalogue: List[Dict[str, Any]], language: str = "en") -> Dict[str, Any]:
    """{"rows": [{no, name, title, shows, calculated, rendered, path, format, described}], "missing": [names the catalogue does not describe]}, in the order of `files`."""
    lang = _lang(language)
    out, missing = [], []
    for n, f in enumerate(files, start=1):
        entry = entry_for(f.get("name", ""), catalogue)
        if entry is None:
            missing.append(f.get("name", ""))
        pick = (lambda k: entry[k][lang]) if entry else (lambda k: TEXT["unknown_" + k][lang] if k != "title" else TEXT["unknown_title"][lang])
        out.append({"no": n, "name": f.get("name", ""), "title": pick("title"), "shows": pick("shows") if entry else TEXT["unknown_shows"][lang],
                    "calculated": entry["calculated"][lang] if entry else TEXT["unknown_trace"][lang], "rendered": entry["rendered"][lang] if entry else TEXT["unknown_trace"][lang],
                    "path": f.get("path") or "", "format": _fmt(f.get("path") or ""), "described": entry is not None})
    return {"rows": out, "missing": missing}


def table(files: List[Dict[str, Any]], catalogue: List[Dict[str, Any]], language: str = "en") -> Dict[str, Any]:
    """The index as the extra table of the cover of the transmittal: {"title", "columns": [[label, share]], "rows": [[cell]]}."""
    lang = _lang(language)
    got = rows(files, catalogue, lang)
    labels = TEXT["columns"][lang]
    shares = (0.05, 0.22, 0.31, 0.24, 0.18)
    body = [[str(r["no"]), r["title"], r["shows"], f"{TEXT['calculated'][lang]}: {r['calculated']}; {TEXT['rendered'][lang]}: {r['rendered']}", r["path"] or "(structured document)"] for r in got["rows"]]
    return {"title": TEXT["heading"][lang], "files_title": TEXT["files_heading"][lang], "columns": [[label, share] for label, share in zip(labels, shares)], "rows": body, "missing": got["missing"]}
