"""Command-line adapter of the fire protection pipeline: `python -m disciplines.fire_protection BUILDING.json --out DIR [--run-id ID]`.

The adapter is the only place that reads and writes files (ADR-0038); the pipeline itself is pure. It writes `run.json` (stages, findings, summary) and one `<document>.json` per document into DIR.
Exit 0 when the run reached its last stage, 1 when a stage was blocked (the reasons are printed in English and Spanish), 2 for a usage or file error.
"""
import argparse
import json
import sys
from pathlib import Path

from disciplines.fire_protection.pipeline import run


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="disciplines.fire_protection", description="Fire detection pipeline over a building description (JSON).")
    ap.add_argument("building")
    ap.add_argument("--out", required=True)
    ap.add_argument("--run-id", default="run-1")
    args = ap.parse_args(argv)
    try:
        building = json.loads(Path(args.building).read_text(encoding="utf-8-sig"))
    except (OSError, ValueError) as exc:
        print(f"ERROR cannot read the building file: {exc}", file=sys.stderr)
        return 2
    result = run(building, run_id=args.run_id)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    docs = result.pop("documents")
    (out / "run.json").write_text(json.dumps(result, indent=1, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8", newline="\n")
    for name, doc in docs.items():
        (out / f"{name}.json").write_text(json.dumps(doc, indent=1, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8", newline="\n")
    stopped = next((r for r in result["results"] if r["status"] != "ok"), None)
    if stopped:
        print(f"ERROR stage {stopped['number']} ({stopped['name']}) is {stopped['status']}: {stopped['message']}", file=sys.stderr)
        for f in stopped["findings"]:
            print(f"ERROR (es) {f['value']['es']}", file=sys.stderr)
        return 1
    print(f"ok: {result['summary']['detectors']} detector(s), {len(docs)} document(s) in {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
