"""The fixed layout of a calculation memory entry (PVW-100, section 3 of the client standard): result, criterion, formula, inputs, substitution, intermediate results, evidence, normative reference and
conclusion, always in this order, so a reader finds the same thing in the same place in every entry. The text of each field is made by the section of the calculation from the numbers of the engine."""
from epc_report.core.blocks import table
from epc_report.pv.texts import tr

FIELDS = ("f_result", "f_criterion", "f_formula", "f_inputs", "f_subst", "f_inter", "f_evidence", "f_norm", "f_concl")


def entry(lang, ident, name_key, values):
    """[heading, table] of an entry; `values` has one text for each of FIELDS."""
    return [{"type": "h", "text": f"[{ident}] {tr(lang, name_key)}"}, table([tr(lang, "col_calc"), ""], [(tr(lang, k), values[k]) for k in FIELDS])]


def entry_titled(lang, ident, title, values):
    """The same entry with a title written by the caller (a section that has its own texts)."""
    return [{"type": "h", "text": f"[{ident}] {title}"}, table([tr(lang, "col_calc"), ""], [(tr(lang, k), values[k]) for k in FIELDS])]


def number(x):
    """A number as the memorandum writes it (up to ten significant figures, no trailing zeros); other values are left as they are."""
    return format(x, ".10g") if isinstance(x, (int, float)) and not isinstance(x, bool) else x


def sci(x) -> str:
    """A small figure as a mantissa times a power of ten, so that the report's number localizer cannot round it to zero."""
    if x == 0:
        return "0"
    exp = int(f"{x:e}".split("e")[1])
    return f"{x / 10 ** exp:.4g} × 10^{exp}"
