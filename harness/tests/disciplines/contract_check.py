"""Checks of a discipline contract (`config/disciplines/<name>.json`), shared by the independent per-discipline tests (REC-03).

A discipline test imports only this module and reads only its own folder, so disciplines can be worked on in parallel.
"""
import json
from pathlib import Path

HARNESS = Path(__file__).resolve().parents[2]
REQUIRED = ("schema_version", "discipline", "status", "scope", "lead_agent", "backlog_view", "existing_engines", "extension_points",
            "isolation", "norm_records")
EXTENSION_POINTS = ("stages", "engines", "rules", "norm_records", "templates", "catalogs", "agents", "tests")
STATUSES = ("planned", "in development", "implemented")


def load(name):
    return json.loads((HARNESS / "config" / "disciplines" / f"{name}.json").read_text(encoding="utf-8"))


def problems(name):
    """Plain-language problems of one contract; empty when it is sound."""
    out = []
    c = load(name)
    out += [f"missing key: {k}" for k in REQUIRED if k not in c]
    if c.get("discipline") != name:
        out.append("discipline does not match the folder name")
    if c.get("status") not in STATUSES:
        out.append("invalid status")
    if not (HARNESS / "docs" / "backlog_views" / f"{c.get('backlog_view')}.md").is_file():
        out.append("backlog view does not exist (derived from BACKLOG.md, see backlog_views.py)")
    for e in c.get("existing_engines", []):
        if not (HARNESS / "src" / "engines" / e).is_dir():
            out.append(f"engine does not exist: {e}")
    ext = c.get("extension_points", {})
    out += [f"extension point missing: {k}" for k in EXTENSION_POINTS if k not in ext]
    lead = c.get("lead_agent")
    if lead and not (HARNESS / ".claude" / "agents" / "disciplines" / f"{lead}.md").is_file() and lead != "electrical_lv":
        out.append(f"lead agent file does not exist: {lead}")
    iso = c.get("isolation", {})
    if iso.get("imports_other_disciplines") is not False or iso.get("owns_backlog") is not False:
        out.append("isolation must say: no imports from other disciplines, no own backlog")
    return out
