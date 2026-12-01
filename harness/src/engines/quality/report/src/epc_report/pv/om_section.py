"""The operation and maintenance section of the PV descriptive report (PV-23): the plan of stage 3, read from `result["om_plan"]` (`epc_pv.om_plan`).

Nothing is invented: a task text and an interval are the engine's; an interval nobody gave is written as to be given by the client.
"""
from epc_report.core.blocks import table
from epc_report.pv.texts import tr


def _row(lang, task):
    months = tr(lang, "om_unset") if task["every_months"] is None else task["every_months"]
    return [task[lang], months, tr(lang, "om_src_" + task["source"])]


def om_blocks(lang, result):
    """The blocks of the section; empty when stage 3 gave no plan (the section is then left out, not invented)."""
    plan = result.get("om_plan")
    if not plan:
        return []
    blocks = [{"type": "h", "text": tr(lang, "h_om")}, {"type": "p", "text": tr(lang, "om_label")},
              table([tr(lang, "om_task"), tr(lang, "om_every"), tr(lang, "om_source")], [_row(lang, t) for t in plan["tasks"]])]
    if plan.get("not_found"):
        blocks.append({"type": "p", "text": tr(lang, "om_notfound", ids=", ".join(g["id"] for g in plan["not_found"]))})
    return blocks
