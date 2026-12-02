"""The operation and maintenance plan of a PV plant (PV-23): the preventive tasks, how often each is done and what the research did not find.

Research-Derived, Pending Verification: the tasks and intervals come from `data/om_reference.json` (two low-effort research passes; no primary document was read, so each task says on what it rests and where sources
disagree). An interval the sources do not give (inverter checks, module cleaning) is NOT invented: the task is listed without one and the client may give it (`every_months`), as the maker's manual or the contract states it.
The client may also set an interval for any task. `not_found` lists what no source gave (string checks, spare parts, safety procedures, response times, KPI targets, Argentine rules) so the plan never looks more complete than it is.
The function is pure.
"""
import json
from functools import lru_cache
from typing import Any, Dict, List, Mapping, Optional

from epc_pv import config
from epc_pv.messages import text
from epc_pv.model import PvError

REFERENCE = config.HERE / "data" / "om_reference.json"


@lru_cache(maxsize=None)
def reference() -> Dict[str, Any]:
    """The research-derived reference of the O&M tasks (pending review)."""
    return json.loads(REFERENCE.read_text(encoding="utf-8"))


def _interval(value: Any, task: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or not 1 <= value <= 120:
        raise PvError("err_om_input", field=task)
    return value


def plan(intervals_months: Optional[Mapping[str, int]] = None, exclude: Optional[List[str]] = None) -> Dict[str, Any]:
    """The plan: {tasks: [{id, en, es, every_months (client's, else the research one, else None), per_year, source: client|research|none, basis, conflict}], not_found, label, status}.

    `intervals_months`: {task id: months} the client sets (1 to 120). `exclude`: task ids that do not apply (for example `roof_maintenance` on a ground plant).
    """
    ref = reference()
    given, skipped = dict(intervals_months or {}), set(exclude or [])
    unknown = (set(given) | skipped) - set(ref["tasks"])
    if unknown:
        raise PvError("err_om_input", field=", ".join(sorted(unknown)))
    tasks = []
    for ident, spec in ref["tasks"].items():
        if ident in skipped:
            continue
        months, source = (_interval(given[ident], ident), "client") if ident in given else (spec["every_months"], "research" if spec["every_months"] is not None else "none")
        tasks.append({"id": ident, "en": spec["en"], "es": spec["es"], "every_months": months, "per_year": None if months is None else round(12.0 / months, 3), "source": source,
                      "basis": spec["basis"], "conflict": spec["conflict"]})
    return {"tasks": tasks, "not_found": [{"id": k, "en": v["en"], "es": v["es"]} for k, v in ref["not_found"].items()], "label": ref["label"], "status": ref["status"],
            "warnings": [text("om_plan_unverified")]}
