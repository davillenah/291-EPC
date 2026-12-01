"""The DC string cable section of the PV calculation memorandum (PV-15): one entry per array, read from `result["dc_cables"]` (stage 3, `epc_pv.size_string_cable`).

Nothing is calculated here: a value is read from the engine row, or it is written 'not available'. The verdict compares two numbers the engine gave (ampacity against design current,
drop against its limit). The resistance used by the engine is not in its row, so the substitution says 'not returned'.
"""
from epc_report.pv import memory_layout as M
from epc_report.pv.calc_memo import _calc
from epc_report.pv.texts import tr


def _chain(lang, row):
    """The entry in the fixed layout of the client standard; every number read from the engine row (the returned inputs, resistance, temperature and margins let a reader repeat the arithmetic)."""
    g, i = M.number, row["inputs"]
    values = {"f_result": tr(lang, "dccable_result", sec=row["section_mm2"], design=row["design_current_a"], amp=row["ampacity_a"], drop=row["drop_pct"]),
              "f_criterion": tr(lang, "dccable_crit", limit=row["limit_pct"]), "f_formula": tr(lang, "dccable_formula"),
              "f_inputs": tr(lang, "dccable_inputs", length=g(i["length_m"]), amb=g(i["ambient_c"]), inst=tr(lang, "inst_" + row["installation"]), isc=g(i["isc_a"]), imp=g(i["imp_a"]), vmp=g(i["vmp_v"]), ns=i["n_series"], k=g(row["isc_factor"])),
              "f_subst": tr(lang, "dccable_subst", k=g(row["isc_factor"]), isc=g(i["isc_a"]), design=g(row["design_current_a"]), tab=g(row["ampacity_table_a"]), kamb=g(row["ambient_factor"]), amp=g(row["ampacity_a"]),
                            length=g(i["length_m"]), res=g(row["resistance_ohm_km"]), imp=g(i["imp_a"]), ns=i["n_series"], vmp=g(i["vmp_v"]), drop=g(row["drop_pct"])),
              "f_inter": tr(lang, "dccable_inter", res=g(row["resistance_ohm_km"]), temp=g(row["conductor_temp_c"]), tab=g(row["ampacity_table_a"]), kamb=g(row["ambient_factor"])),
              "f_evidence": tr(lang, "dccable_evidence"), "f_norm": tr(lang, "dccable_norm", label=row["label"], status=row["status"]),
              "f_concl": tr(lang, "dccable_concl_ok", dm=g(row["drop_margin_pct"]), limit=g(row["limit_pct"]), am=g(row["ampacity_margin_a"]))}
    return M.entry(lang, "C-16", "c_dccable", values)


def _entry(lang, row):
    data = tr(lang, "dccable_data", length=row["length_m"], amb=row["ambient_c"], inst=row["installation"], k=row["isc_factor"])
    if not row["ok"]:
        return _calc(lang, "C-16", "c_dccable", data, tr(lang, "dccable_formula"), tr(lang, "not_returned"), tr(lang, "dccable_none", reason=row["reason"]),
                     tr(lang, "dccable_crit", limit=row["limit_pct"]), "fails")
    if "inputs" in row:                 # the engine of this version returns what the arithmetic needs; an older row keeps the short entry
        return _chain(lang, row)
    result = tr(lang, "dccable_result", sec=row["section_mm2"], design=row["design_current_a"], amp=row["ampacity_a"], drop=row["drop_pct"])
    ok = row["ampacity_a"] >= row["design_current_a"] and row["drop_pct"] <= row["limit_pct"]
    return _calc(lang, "C-16", "c_dccable", data, tr(lang, "dccable_formula"), tr(lang, "not_returned"), result, tr(lang, "dccable_crit", limit=row["limit_pct"]), "complies" if ok else "fails")


def dc_cable_blocks(lang, result):
    """The blocks of the section; empty when stage 3 sized no DC cable (the section is then left out, not invented)."""
    rows = result.get("dc_cables") or []
    if not rows:
        return []
    blocks = [{"type": "h", "text": tr(lang, "h_dccable")}, {"type": "p", "text": tr(lang, "l_dccable")}]
    for row in rows:
        blocks += [{"type": "p", "text": f"{tr(lang, 'array')} {row['array']}"}] + _entry(lang, row)
    return blocks


def dc_cable_line(lang, result):
    """The one-line value of the summary row: the first array's section and drop, or None when no cable was sized or it was not sized."""
    rows = [r for r in result.get("dc_cables") or [] if r["ok"]]
    return tr(lang, "dccable_line", sec=rows[0]["section_mm2"], drop=rows[0]["drop_pct"]) if rows else None
