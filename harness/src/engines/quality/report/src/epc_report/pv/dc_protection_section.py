"""The DC string protection section of the PV calculation memorandum (PV-16): one entry per array, read from `result["dc_protection"]` (stage 3, `epc_pv.string_fuse`).

Nothing is calculated here: a value is read from the engine row or written 'not available'. The need is the engine's (`fuse_needed`: true, false or unknown); a conflict is reported as
such and no rating is invented.
"""
from epc_report.pv import memory_layout as M
from epc_report.pv.calc_memo import _calc
from epc_report.pv.texts import tr


def _need(lang, row):
    return tr(lang, {True: "dcprot_need", False: "dcprot_noneed", None: "dcprot_unknown"}[row["fuse_needed"]])


def _chain(lang, row):
    """The entry in the fixed layout of the client standard, from the numbers the engine returns with its answer."""
    g, i = M.number, row["inputs"]
    limit = f"{g(i['module_max_series_fuse_a'])} A" if i["module_max_series_fuse_a"] is not None else tr(lang, "dcprot_nolimit")
    ratings = ", ".join(g(r) for r in i["fuse_ratings_a"]) if i["fuse_ratings_a"] else tr(lang, "dcprot_nolist")
    isc, np_ = g(i["isc_a"]), i["strings_in_parallel"]
    upper = f"min({g(row['upper_factor'])} × {isc}, {g(i['module_max_series_fuse_a'])})" if i["module_max_series_fuse_a"] is not None else f"{g(row['upper_factor'])} × {isc}"
    if row["conflict"]:
        result, concl = tr(lang, "dcprot_conflict"), tr(lang, "dcprot_concl_conflict", lo=g(row["lower_a"]), hi=g(row["upper_a"]))
    else:
        rating = tr(lang, "dcprot_rating", a=g(row["selected_a"])) if row["selected_a"] is not None else tr(lang, "dcprot_norating")
        result = tr(lang, "dcprot_result", need=_need(lang, row), lo=g(row["lower_a"]), hi=g(row["upper_a"]), rating=rating)
        concl = tr(lang, "dcprot_concl", need=_need(lang, row), lo=g(row["lower_a"]), hi=g(row["upper_a"]), rating=rating)
    values = {"f_result": result, "f_criterion": tr(lang, "dcprot_crit"), "f_formula": tr(lang, "dcprot_formula_full", lf=g(row["lower_factor"]), uf=g(row["upper_factor"])),
              "f_inputs": tr(lang, "dcprot_inputs", isc=isc, np=np_, limit=limit, ratings=ratings),
              "f_subst": tr(lang, "dcprot_subst", np=np_, isc=isc, rev=g(row["reverse_current_a"]), limit=limit, lf=g(row["lower_factor"]), lo=g(row["lower_a"]), upper=upper, hi=g(row["upper_a"])),
              "f_inter": tr(lang, "dcprot_inter", rev=g(row["reverse_current_a"]), lo=g(row["lower_a"]), hi=g(row["upper_a"])), "f_evidence": tr(lang, "dccable_evidence"),
              "f_norm": tr(lang, "dcprot_norm", label=row["label"], status=row["status"]), "f_concl": concl}
    return M.entry(lang, "C-17", "c_dcprot", values)


def _entry(lang, row):
    if "inputs" in row:                 # the engine of this version returns what the arithmetic needs; an older row keeps the short entry
        return _chain(lang, row)
    limit = row.get("module_max_series_fuse_a")
    data = tr(lang, "dcprot_data", limit=tr(lang, "n_a") if limit is None else f"{limit} A")
    rating = tr(lang, "dcprot_rating", a=row["selected_a"]) if row["selected_a"] is not None else tr(lang, "dcprot_norating")
    if row["conflict"]:
        result, verdict = tr(lang, "dcprot_conflict"), "fails"
    else:
        result, verdict = tr(lang, "dcprot_result", need=_need(lang, row), lo=row["lower_a"], hi=row["upper_a"], rating=rating), "not_verified"
    return _calc(lang, "C-17", "c_dcprot", data, tr(lang, "dcprot_formula"), tr(lang, "not_returned"), result, tr(lang, "dcprot_crit"), verdict)


def dc_protection_blocks(lang, result):
    """The blocks of the section; empty when stage 3 gave no DC protection (the section is then left out, not invented)."""
    rows = result.get("dc_protection") or []
    if not rows:
        return []
    blocks = [{"type": "h", "text": tr(lang, "h_dcprot")}, {"type": "p", "text": tr(lang, "l_dcprot")}]
    for row in rows:
        blocks += [{"type": "p", "text": f"{tr(lang, 'array')} {row['array']}"}] + _entry(lang, row)
    return blocks


def dc_protection_line(lang, result):
    """The one-line value of the summary row (first array), or None without a DC protection result."""
    rows = result.get("dc_protection") or []
    return tr(lang, "dcprot_line", need=_need(lang, rows[0])) if rows else None
