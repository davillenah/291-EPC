"""Numbers in the text of a report, written the way the reader of the language writes them (PV-16).

`localize(report, lang)` returns a copy of the report whose text shows long decimals rounded to two places and groups the thousands: English `47,983.54`, Spanish `47.983,54`. It changes how a number is
written, never its value: the `facts` that the audit compares are left as they are. Codes (`C-05`, `SIM02-PV`, `TR-001`), versions (`0.1.0`) and dates (`2026-11-27`) are not numbers here and stay as written.
"""
import re

DECIMALS = 2
SEPARATORS = {"en": (",", "."), "es": (".", ",")}       # (thousands, decimal)
_SCIENTIFIC = re.compile(r"(?<![\w.])-?\d+(?:\.\d+)?e[+-]?\d+(?![\w.])", re.I)
_NEGATIVE_ZERO = re.compile(r"(?<![\w.])-(0(?:\.0+)?)(?![\w.]|\d)")
_NUMBER = re.compile(r"\d{4}-\d{2}-\d{2}|(?<![\w.,])(\d+)(?:\.(\d+))?(?![^\W²³]|\.\d)")


def _write(match, lang, decimals=DECIMALS):
    whole, frac = match.group(1), match.group(2)
    if whole is None:
        return match.group(0)                              # a date
    if len(whole) > 1 and whole.startswith("0"):
        return match.group(0)                              # a code such as 001 or 05
    thousands, decimal = SEPARATORS.get(lang, SEPARATORS["en"])
    if frac is not None and len(frac) > decimals:
        rounded = f"{float(match.group(0)):.{decimals}f}".rstrip("0").rstrip(".")
        whole, _, frac = rounded.partition(".")
        frac = frac or None
    text = f"{int(whole):,}".replace(",", thousands) if len(whole) > 4 else whole
    return text + (decimal + frac if frac is not None else "")


def _plain(value):
    """Python's `1.1e+18` written out and `-0.0` written as `0`: a reader never sees the exponent notation or a negative zero."""
    value = _SCIENTIFIC.sub(lambda m: f"{float(m.group(0)):.{DECIMALS}f}", value)
    return _NEGATIVE_ZERO.sub(lambda m: m.group(1), value)


def text(value, lang, decimals=DECIMALS):
    """One string with its numbers written for `lang`, long decimals rounded to `decimals` places."""
    return _NUMBER.sub(lambda m: _write(m, lang, decimals), _plain(value))


def _walk(value, lang, decimals=DECIMALS):
    if isinstance(value, str):
        return text(value, lang, decimals)
    if isinstance(value, (list, tuple)):
        return type(value)(_walk(v, lang, decimals) for v in value)
    if isinstance(value, dict):
        return {k: _walk(v, lang, decimals) for k, v in value.items()}
    return value


def _figure(block, lang, decimals=DECIMALS):
    """A figure with its caption and its text labels written for `lang`; colours, sizes and coordinates are left alone."""
    out = dict(block)
    if isinstance(out.get("caption"), str):
        out["caption"] = text(out["caption"], lang, decimals)
    out["shapes"] = [dict(s, text=text(s["text"], lang, decimals)) if isinstance(s.get("text"), str) else s for s in block.get("shapes", [])]
    return out


def localize(report, lang, decimals=DECIMALS):
    """The report with the numbers of its text written for `lang` (title, subtitle, footer and every block, figure captions and labels included); a memorandum whose substitutions must be
    repeatable asks for more `decimals`."""
    out = dict(report)
    for key in ("title", "subtitle", "footer"):
        if isinstance(out.get(key), str):
            out[key] = text(out[key], lang, decimals)
    out["blocks"] = [_figure(b, lang, decimals) if b.get("type") == "figure" else _walk(b, lang, decimals) for b in report["blocks"]]
    return out
