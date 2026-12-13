"""The PV calculation memorandum (ADR-0043): data, formula, substitution, result, criterion and verdict, with a transition paragraph between sections.

It is built from the result of `epc_pv` and the input document the engine received. It calculates nothing: every number is read from one of the two, a quantity the engine
does not return is written 'not available', and a calculation no engine does yet is listed as 'not verified'. A verdict is a comparison of two numbers the engine gave.
"""
import re

from epc_report.core.blocks import table
from epc_report.core.numbers import localize
from epc_report.pv.texts import tr


def _calc(lang, ident, name_key, data, formula, subst, result, criterion, verdict):
    rows = [(tr(lang, "data"), data), (tr(lang, "formula"), formula), (tr(lang, "subst"), subst), (tr(lang, "result"), result), (tr(lang, "criterion"), criterion), (tr(lang, "check"), tr(lang, verdict))]
    return [{"type": "h", "text": f"[{ident}] {tr(lang, name_key)}"}, table([tr(lang, "col_calc"), ""], rows)]


def _series_substitution(lang, rng, inv):
    """The substitution of the series formula with the inverter limits of the array and the range the engine returned; `not available` without the inverter data."""
    if not isinstance(inv, dict) or not all(k in inv for k in ("vdc_max_v", "mppt_v_max", "mppt_v_min")):
        return tr(lang, "not_returned")
    return (f"N_s,max = min(⌊{inv['vdc_max_v']} / Voc(Tmin)⌋, ⌊{inv['mppt_v_max']} / Vmp(Tmin)⌋) = {rng['s_max']};  N_s,min = ⌈{inv['mppt_v_min']} / Vmp(Tc,max)⌉ = {rng['s_min']}")


def _series(lang, array, spec):
    from epc_report.pv.array_entries import series_entry
    chain = series_entry(lang, array, spec)
    return chain if chain else _series_short(lang, array, spec)


def _series_short(lang, array, spec):
    s = array["strings"]
    mod, inv = (spec or {}).get("module"), (spec or {}).get("inverter")
    if isinstance(mod, dict) and isinstance(inv, dict):
        data = f"Voc = {mod['voc_v']} V, Vmp = {mod['vmp_v']} V, βVoc = {mod['beta_voc_pct_c']} %/°C; Vdc,max = {inv['vdc_max_v']} V, MPPT {inv['mppt_v_min']}-{inv['mppt_v_max']} V"
    else:
        data = tr(lang, "n_a")                      # the array comes from a roof plane or a site fill: its module and inverter data are not in the input under this id
    rng = s["series_range"]
    ok = rng["s_min"] <= s["n_series"] <= rng["s_max"]
    return _calc(lang, "C-05 / C-07 / C-08", "c_series", data, "N_s,max = min(⌊Vdc,max / Voc(Tmin)⌋, ⌊Vmppt,max / Vmp(Tmin)⌋);  N_s,min = ⌈Vmppt,min / Vmp(Tc,max)⌉",
                 _series_substitution(lang, rng, inv), f"N_s,min = {rng['s_min']}; N_s,max = {rng['s_max']}; N_s = {s['n_series']}", f"{rng['s_min']} ≤ N_s ≤ {rng['s_max']}", "complies" if ok else "fails")


def _mppt_substitution(lang, s, spec):
    """The substitution of the current limit with the inverter and module data of the array and the limit the engine returned; `not available` without that data."""
    mod, inv = (spec or {}).get("module"), (spec or {}).get("inverter")
    if not (isinstance(mod, dict) and isinstance(inv, dict) and "imp_a" in mod and "i_max_input_a" in inv):
        return tr(lang, "not_returned")
    return f"N_p ≤ ⌊{inv['i_max_input_a']} / {mod['imp_a']}⌋ = {s['strings_per_mppt_limit']}" + ("" if inv.get("isc_max_input_a") is None else f" (Isc,max = {inv['isc_max_input_a']} A)")


def _mppt(lang, array, spec=None):
    from epc_report.pv.array_entries import mppt_entry
    chain = mppt_entry(lang, array, spec)
    return chain if chain else _mppt_short(lang, array, spec)


def _mppt_short(lang, array, spec=None):
    s = array["strings"]
    return _calc(lang, "C-09", "c_mppt", f"strings/inverter = {s['strings_per_inverter']}", "N_p ≤ ⌊I_mppt,max / I_mp⌋  and  N_p ≤ ⌊Isc,max / (k·Isc)⌋", _mppt_substitution(lang, s, spec),
                 f"N_p = {s['strings_per_mppt']}", f"N_p ≤ {s['strings_per_mppt_limit']}", "complies" if s["strings_per_mppt"] <= s["strings_per_mppt_limit"] else "fails")


def _ratio(lang, array, spec=None):
    from epc_report.pv.array_entries import ratio_entry
    return ratio_entry(lang, array, spec)


def _energy(lang, array):
    from epc_report.pv.array_entries import energy_entry, annual_hours
    return energy_entry(lang, array, annual_hours(array))


def _shading(lang, result, specs):
    from epc_report.pv.shading_section import shading_blocks      # imported here: the section reads `_calc` of this module
    return shading_blocks(lang, result, specs)


def _dc_cable(lang, result):
    from epc_report.pv.dc_cable_section import dc_cable_blocks      # imported here: the section reads `_calc` of this module
    return dc_cable_blocks(lang, result)


def _dc_protection(lang, result):
    from epc_report.pv.dc_protection_section import dc_protection_blocks      # imported here: the section reads `_calc` of this module
    return dc_protection_blocks(lang, result)


def _earthing(lang, result):
    from epc_report.pv.earthing_section import earthing_blocks      # imported here: the section reads `_calc` of this module
    return earthing_blocks(lang, result)


def _present(result):
    """The calculations the memorandum prints, in order of the document."""
    charts = result.get("charts") or {}
    return (["C-05", "C-07", "C-08", "C-09", "C-10", "C-13"] + (["C-14", "C-15"] if charts.get("abacus") and charts.get("disk") else []) + (["C-16"] if result.get("dc_cables") else [])
            + (["C-17"] if result.get("dc_protection") else []) + (["C-18"] if result.get("earthing") else []))


def _trace(lang, d, result):
    from epc_report.pv.evidence_section import blocks      # imported here: the section reads nothing of this module but the order of the calculations
    return blocks(_present(result), d.get("trace"), lang)


def verifications(lang, arrays):
    """The rows of the summary table: one per array and calculation, with the verdict the sections reached."""
    rows = []
    for a in arrays:
        s, rng = a["strings"], a["strings"]["series_range"]
        ok1 = rng["s_min"] <= s["n_series"] <= rng["s_max"]
        ok2 = s["strings_per_mppt"] <= s["strings_per_mppt_limit"]
        rows += [[f"{a['id']} C-08", "N_s", s["n_series"], f"{rng['s_min']}-{rng['s_max']}", tr(lang, "complies" if ok1 else "fails")],
                 [f"{a['id']} C-09", "N_p", s["strings_per_mppt"], f"≤ {s['strings_per_mppt_limit']}", tr(lang, "complies" if ok2 else "fails")],
                 [f"{a['id']} C-10", "R", a["dc_ac_ratio"], "-", tr(lang, "not_verified")]]
    return rows


def _cable_row(lang, r):
    ok = r["ok"] and r["ampacity_a"] >= r["design_current_a"] and r["drop_pct"] <= r["limit_pct"]
    return [f"{r['array']} C-16", "ΔU %", r["drop_pct"] if r["ok"] else "-", f"≤ {r['limit_pct']}", tr(lang, "complies" if ok else "fails")]


def _fuse_row(lang, r):
    selected = "-" if r["selected_a"] is None else r["selected_a"]
    return [f"{r['array']} C-17", "I_fus (A)", selected, f"{r['lower_a']}-{r['upper_a']}", tr(lang, "fails" if r["conflict"] else "not_verified")]


def _bond_row(lang, r):
    return ["C-18", "S (mm²)", "-" if r["min_mm2"] is None else r["min_mm2"], "-", tr(lang, "not_verified")]


def dc_verifications(lang, result):
    """The rows of the summary table for the DC cable (C-16), the string fuse (C-17) and the frame bonding (C-18) the engine returned."""
    bond = result.get("earthing") or []
    groups = ((_cable_row, result.get("dc_cables") or []), (_fuse_row, result.get("dc_protection") or []), (_bond_row, bond if isinstance(bond, list) else [bond]))
    return [row(lang, r) for row, items in groups for r in items]


def numbered(blocks):
    """The numbered headings (`N. Title`) renumbered in the order they appear, so a section that is added or left out never repeats a number."""
    out, n = [], 0
    for b in blocks:
        head = re.match(r"\d+\. (.*)", b["text"], re.S) if b.get("type") == "h" else None
        n += bool(head)
        out.append(dict(b, text=f"{n}. {head.group(1)}") if head else b)
    return out


def count_states(lang, arrays):
    """How many verifications comply, do not comply and are not verified (from the table rows, nothing else)."""
    states = [r[4] for r in verifications(lang, arrays)]
    return [states.count(tr(lang, k)) for k in ("complies", "fails", "not_verified")]


def pv_calc_memo(d, inputs, project, lang="en"):
    """The memorandum as a report structure. `d` is the document of `epc_pv` (`result`, `engine`); `inputs` the document the engine received (`site`, `arrays` with `module` and `inverter`)."""
    result, specs = d["result"], {str(s["id"]): s for s in inputs.get("arrays", [])}
    blocks = [{"type": "p", "text": tr(lang, "engine_line", name=d["engine"]["name"], version=d["engine"]["version"]) + " " + tr(lang, "edit_mode")},
              {"type": "h", "text": tr(lang, "h_input")}, {"type": "p", "text": tr(lang, "t_input")}, {"type": "h", "text": tr(lang, "h_strings")}, {"type": "p", "text": tr(lang, "l_strings")}]
    for a in result["arrays"]:
        blocks += _series(lang, a, specs.get(str(a["id"]))) + _mppt(lang, a, specs.get(str(a["id"])))
    blocks += [{"type": "p", "text": tr(lang, "t_strings")}, {"type": "h", "text": tr(lang, "h_power")}, {"type": "p", "text": tr(lang, "l_power")}]
    for a in result["arrays"]:
        blocks += _ratio(lang, a, specs.get(str(a["id"])))
    blocks += [{"type": "p", "text": tr(lang, "t_power")}, {"type": "h", "text": tr(lang, "h_energy")}, {"type": "p", "text": tr(lang, "l_energy")}]
    for a in result["arrays"]:
        blocks += _energy(lang, a)
    blocks += [{"type": "p", "text": tr(lang, "t_energy")}] + _shading(lang, result, specs)
    blocks += _dc_cable(lang, result)
    blocks += _dc_protection(lang, result)
    blocks += _earthing(lang, result)
    blocks += [{"type": "h", "text": tr(lang, "h_pending")}, {"type": "p", "text": tr(lang, "pending_list")},
               {"type": "p", "text": tr(lang, "t_pending")}, {"type": "h", "text": tr(lang, "h_summary")},
               table([tr(lang, k) for k in ("col_calc", "col_mag", "col_val", "col_lim", "col_state")], verifications(lang, result["arrays"]) + dc_verifications(lang, result))]
    blocks = numbered(blocks + _trace(lang, d, result))
    totals = result["totals"]
    return localize({"title": tr(lang, "memo_title"), "subtitle": project, "footer": f"{tr(lang, 'memo_title')} - {project}", "blocks": blocks,
                     "facts": {"pv.dc_kwp": totals["dc_kwp"], "pv.ac_kw": totals["ac_kw"], "pv.ac_kwh": totals["ac_kwh"], "pv.modules": sum(a["modules"] for a in result["arrays"])}}, lang, decimals=4)
