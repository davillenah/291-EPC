#!/usr/bin/env python3
"""Per-discipline views and reports of BACKLOG.md, derived and never edited by hand (REC-01, REC-05).

  python harness/tools/build/backlog_views.py           (re)write harness/docs/backlog_views/
  python harness/tools/build/backlog_views.py --check   fail when a view differs from what BACKLOG.md gives

BACKLOG.md stays the only place for pending work (ADR-0012). Each view lists the tasks of one discipline by status (DONE `[x]`,
PARTIAL `[~]`, MISSING `[ ]`, BLOCKED = not done and marked as an owner task, DEPRECATED = the text says so), grouped as
Epic (the `##` section) > Feature (the ID prefix, one family of tasks) > Task. The map from ID prefix to discipline, the temporary priority of each
discipline (P0, P1, P2) and the keywords for cross-discipline mentions are in `backlog_disciplines.json`; the judgement classes of open tasks (critical path, professional, production, nice to have) are in `roadmap_classes.json`.
Standard library only; the output has no dates, so it is reproducible.
"""
import argparse
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
BACKLOG = REPO / "docs" / "BACKLOG.md"
MAP = HERE / "backlog_disciplines.json"
OUT = REPO / "docs" / "backlog_views"
TASK = re.compile(r"^\s*- \[([ x~])\] (.*)$")
TASK_ID = re.compile(r"\*\*(\((?:Owner|Dueño)\) )?([A-Z][A-Z0-9]*)-([0-9A-Za-z.]+)")
DEPRECATED = re.compile(r"\b(deprecated|obsolete|superseded|obsoleto|descartad[oa])\b", re.I)
ORDER = ["DONE", "PARTIAL", "MISSING", "BLOCKED", "DEPRECATED"]


def classify(mark, owner, text):
    if DEPRECATED.search(text) and mark != "x":
        return "DEPRECATED"
    if mark == "x":
        return "DONE"
    if owner:
        return "BLOCKED"
    return "PARTIAL" if mark == "~" else "MISSING"


def clean(text, limit):
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    return re.sub(r"\s+", " ", re.sub(r"[*`]", "", text)).strip()[:limit]


def parse(text, prefixes):
    """List of task dicts of BACKLOG.md: discipline, id, status, title, line, epic, feature, text."""
    tasks, epic = [], "(top of file)"
    for n, line in enumerate(text.splitlines(), 1):
        if line.startswith("## "):
            epic = clean(line[3:], 90)
        m = TASK.match(line)
        found = m and TASK_ID.search(m.group(2))
        if not found:
            continue
        owner, prefix, num = found.groups()
        body = m.group(2)
        title = body.split("·", 1)[-1] if "·" in body[:80] else body
        tasks.append({"discipline": prefixes.get(prefix, "platform"), "id": f"{prefix}-{num}", "status": classify(m.group(1), owner, body),
                      "title": clean(title, 200), "line": n, "epic": epic, "feature": prefix, "text": body})
    return tasks


def _epic_block(epic, sel):
    out = [f"### Epic: {epic}", ""]
    for feat in dict.fromkeys(t["feature"] for t in sel if t["epic"] == epic):
        out.append(f"**Feature {feat}**")
        out += [f"- `{t['id']}` (line {t['line']}) {t['title']}" for t in sel if t["epic"] == epic and t["feature"] == feat]
        out.append("")
    return out


def _status_sections(mine):
    """The `## <status>` blocks of one view: epic, then feature, then task."""
    out = []
    for s in ORDER:
        sel = [t for t in mine if t["status"] == s]
        if sel:
            out += [f"## {s} ({len(sel)})", ""]
            for epic in dict.fromkeys(t["epic"] for t in sel):
                out += _epic_block(epic, sel)
    return out


def _class_line(t, cls):
    info = cls["tasks"][t["id"]]
    waiting = " " + info["waiting"] if info.get("waiting") else ""
    return f"- `{t['id']}` [{t['status']}]{waiting} {info['note'] or t['title'][:100]}"


def _waiting_lines(opened, cls):
    waits = {}
    for t in opened:
        w = cls["tasks"][t["id"]].get("waiting")
        if w:
            waits.setdefault(w, []).append(t["id"])
    if not waits:
        return []
    return ["### Waiting (cannot advance without the owner, a standard or data)", ""] + [f"- {w} ({len(ids)}): " + ", ".join(f"`{i}`" for i in ids) for w, ids in sorted(waits.items())] + [""]


CLASS_NOTE = "Judgement of the 2026-11-29 roadmap analysis (`tools/build/roadmap_classes.json`); status stays in BACKLOG.md. WAITING_FOR_OWNER, WAITING_FOR_STANDARD and WAITING_FOR_DATA mark a task that cannot advance without the owner, a standard or data."


def _class_groups(opened, cls):
    out = []
    for code, name in cls["classes"].items():
        sel = [t for t in opened if cls["tasks"][t["id"]]["class"] == code]
        if sel:
            out += [f"### {name} ({len(sel)})", ""] + [_class_line(t, cls) for t in sel] + [""]
    return out


def _class_sections(mine, cfg):
    """The roadmap classes of the open tasks of one view (empty when none is classified)."""
    cls = cfg.get("roadmap_classes", {})
    known = cls.get("tasks", {})
    opened = [t for t in mine if t["status"] != "DONE" and t["id"] in known]
    if not opened:
        return []
    unclassified = [t["id"] for t in mine if t["status"] not in ("DONE", "DEPRECATED") and t["id"] not in known]
    out = ["## Roadmap classes of the open tasks", "", CLASS_NOTE, ""] + _class_groups(opened, cls) + _waiting_lines(opened, cls)
    if unclassified:
        out += ["### Not classified", ""] + [f"- `{i}`" for i in unclassified] + [""]
    return out


def _mention_section(d, tasks, rx):
    other = [t for t in tasks if t["discipline"] != d and rx.search(t["text"])] if rx else []
    if not other:
        return []
    return [f"## Mentioned by tasks of other disciplines ({len(other)})", "",
            "Matched by keyword (`backlog_disciplines.json`), not by ID prefix; read the task to see how it relates.", ""] + \
           [f"- `{t['id']}` [{t['status']}] ({t['discipline']}, line {t['line']}) {t['title'][:140]}" for t in other] + [""]


def _view(d, pr, mine, tasks, cfg, rx):
    counts = {s: sum(1 for t in mine if t["status"] == s) for s in ORDER}
    out = [f"# Backlog report: {d} ({pr})", "",
           "Generated from `docs/BACKLOG.md` by `tools/build/backlog_views.py`. Do not edit; edit BACKLOG.md.",
           "Grouped as Epic (`##` section) > Feature (ID prefix) > Task. Line numbers point into BACKLOG.md.", "",
           "Status: " + ", ".join(f"{s} {counts[s]}" for s in ORDER), ""]
    out += _status_sections(mine) + _class_sections(mine, cfg) + _mention_section(d, tasks, rx)
    return "\n".join(out), counts


def _index(rows):
    rows.sort(key=lambda r: (r[0], r[1]))
    return "\n".join(["# Backlog views by discipline", "",
        "Generated from `docs/BACKLOG.md` (single source of truth) by `tools/build/backlog_views.py`. Do not edit.",
        "P0, P1 and P2 are a temporary priority (owner decision 2026-11-29): P0 electrical, P1 photovoltaics, P2 the rest.", "",
        "| Priority | Discipline | " + " | ".join(ORDER) + " | Total |", "|---|---|" + "---|" * (len(ORDER) + 1)] + [r[2] for r in rows] + [""])


def render(tasks, cfg):
    """{file name: text}: one view per discipline plus INDEX.md."""
    prio = cfg.get("priority", {})
    default = cfg.get("default_priority", "P2")
    mentions = {d: re.compile(rx, re.I) for d, rx in cfg.get("mentions", {}).items()}
    names = sorted({t["discipline"] for t in tasks} | set(cfg.get("disciplines", [])))
    files, rows = {}, []
    for d in names:
        mine = [t for t in tasks if t["discipline"] == d]
        pr = prio.get(d, default)
        files[f"{d}.md"], counts = _view(d, pr, mine, tasks, cfg, mentions.get(d))
        rows.append((pr, d, f"| {pr} | [{d}]({d}.md) | " + " | ".join(str(counts[s]) for s in ORDER) + f" | {len(mine)} |"))
    files["INDEX.md"] = _index(rows)
    return files


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args(argv)
    cfg = json.loads(MAP.read_text(encoding="utf-8"))
    classes = HERE / "roadmap_classes.json"
    cfg["roadmap_classes"] = json.loads(classes.read_text(encoding="utf-8")) if classes.is_file() else {}
    files = render(parse(BACKLOG.read_text(encoding="utf-8"), cfg["prefixes"]), cfg)
    if a.check:
        stale = [n for n, t in files.items() if not (OUT / n).is_file() or (OUT / n).read_bytes() != t.encode("utf-8")]
        stale += [p.name for p in OUT.glob("*.md") if p.name not in files] if OUT.is_dir() else []
        if stale:
            print("Out of date: " + ", ".join(sorted(stale)) + " (run backlog_views.py)")
            return 1
        return 0
    OUT.mkdir(parents=True, exist_ok=True)
    for old in OUT.glob("*.md"):
        if old.name not in files:
            print(f"stale view left in place (no deletes): {old.name}")
    for n, t in files.items():
        (OUT / n).write_text(t, encoding="utf-8", newline="\n")
    print(f"wrote {len(files)} views to {OUT.relative_to(REPO.parent)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
