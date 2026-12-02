#!/usr/bin/env python3
"""Reader and check of `harness/config/ai_runtime.json` (REC-02).

The file holds execution policy and runtime switches only. Model, effort, tools and skills belong to the roster; any such key
anywhere in the file is an error, so the roster stays the single source (ADR-0012). Turning `multi_agent` on is a data change.

  python harness/tools/build/ai_runtime.py --check
"""
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
CONFIG = REPO / "config" / "ai_runtime.json"
SCHEMA = REPO / "schemas" / "ai_runtime.schema.json"
ROSTER_KEYS = {"model", "default_model", "effort", "default_effort", "tools", "skills"}


def load(path=CONFIG):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def problems(cfg, schema):
    """Plain-language problems; empty when the file is valid and holds no roster data."""
    out = []

    def walk(node, where):
        if isinstance(node, dict):
            for k, v in node.items():
                if k in ROSTER_KEYS:
                    out.append(f"{where}{k}: roster data (model, effort, tools, skills) must stay in the roster")
                walk(v, f"{where}{k}.")

    walk(cfg, "")
    props = schema["properties"]
    for k in cfg:
        if k not in props:
            out.append(f"{k}: not allowed")
    for k in schema["required"]:
        if k not in cfg:
            out.append(f"{k}: missing")
    return out


def main(argv=None):
    issues = problems(load(), json.loads(SCHEMA.read_text(encoding="utf-8")))
    for i in issues:
        print(i)
    return 1 if issues else 0


if __name__ == "__main__":
    sys.exit(main())
