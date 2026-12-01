"""The frame bonding section of the PV calculation memorandum (PV-17): read from `result["earthing"]` (stage 3, `epc_pv.bonding_conductor`).

Nothing is calculated here: the minimum section is the engine's; when no source gave one it is written as not sized, never guessed.
"""
from epc_report.pv import memory_layout as M
from epc_report.pv.calc_memo import _calc
from epc_report.pv.texts import tr


def _entry(lang, row):
    lp = tr(lang, "yes" if row["lightning_protection"] else "no")
    size = row["min_mm2"]
    result = tr(lang, "earth_result", mm2=M.number(size)) if size is not None else tr(lang, "earth_none")
    values = {"f_result": result, "f_criterion": tr(lang, "earth_crit"), "f_formula": tr(lang, "earth_formula"), "f_inputs": tr(lang, "earth_inputs", material=tr(lang, "mat_" + row["material"]), lp=lp),
              "f_subst": tr(lang, "earth_subst", material=tr(lang, "mat_" + row["material"]), lp=lp, mm2=M.number(size)) if size is not None else tr(lang, "not_returned"),
              "f_inter": tr(lang, "earth_inter", mm2=M.number(size)) if size is not None else tr(lang, "not_returned"), "f_evidence": tr(lang, "dccable_evidence"),
              "f_norm": tr(lang, "earth_norm", label=row.get("label", ""), status=row.get("status", "")),
              "f_concl": tr(lang, "earth_concl", mm2=M.number(size)) if size is not None else tr(lang, "earth_concl_none")}
    return M.entry(lang, "C-18", "c_earth", values)


def earthing_blocks(lang, result):
    """The blocks of the section; empty when stage 3 gave no earthing (the section is then left out, not invented)."""
    row = result.get("earthing")
    if not row:
        return []
    return [{"type": "h", "text": tr(lang, "h_earth")}, {"type": "p", "text": tr(lang, "l_earth")}] + _entry(lang, row)


def earthing_line(lang, result):
    """The one-line value of the summary row, or None when there is no earthing result or no section was sized."""
    row = result.get("earthing")
    return tr(lang, "earth_line", mm2=row["min_mm2"], material=row["material"]) if row and row["min_mm2"] is not None else None
