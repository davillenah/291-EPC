"""Lifetime economics of a plant (PV-22): net present value, internal rate of return, levelised cost of energy, payback and the total life-cycle cost, year by year.

Research-Derived, Pending Verification: the formulas are those of `data/feasibility/feasibility_methods.json` (a course summary, not verified): VAN = sum(CF_n / (1+d)^n) - I0, LCOE = (I0 + sum(O&M_n / (1+d)^n)) / sum(E_n / (1+d)^n),
TIR = the d that gives VAN = 0. Every parameter is the client's own and is REQUIRED: capex, O&M, price, discount rate, degradation and escalations are never defaulted (the `feasibility/` tables are references only).
Conventions (assumptions): year 1 has no degradation (E_n = E_1 (1 - g)^(n-1)); the price and the O&M rise from year 2 ((1 + e)^(n-1)); cash flows arrive at the end of each year; the investment is at year 0; every energy unit is
paid at the price (all used on site, no export, no taxes, no financing). Rates are kept real or nominal consistently by the caller. The function is pure.
"""
import math
from typing import Any, Dict, List, Optional

from epc_pv.messages import text
from epc_pv.model import PvError

LABEL, STATUS = "Research-Derived, Pending Verification", "pending review"
MAX_YEARS = 60
FIELDS = ("energy_kwh_year", "capex", "om_year", "price_kwh", "years", "discount_rate_pct", "degradation_pct_year", "price_escalation_pct_year", "om_escalation_pct_year")
POSITIVE = ("energy_kwh_year", "capex", "price_kwh", "years")


def _refuse(field: str) -> PvError:
    return PvError("err_economics_input", field=field, max_years=MAX_YEARS)


def _check_field(name: str, v: Any) -> None:
    if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v):
        raise _refuse(name)
    if (name in POSITIVE and v <= 0) or (name in ("om_year", "degradation_pct_year") and v < 0):
        raise _refuse(name)


def _check(values: Dict[str, Any]) -> None:
    for name in FIELDS:
        _check_field(name, values[name])
    years = values["years"]
    if years != int(years) or years > MAX_YEARS:
        raise _refuse("years")
    if values["degradation_pct_year"] >= 100.0:
        raise _refuse("degradation_pct_year")
    if values["discount_rate_pct"] <= -100.0:
        raise _refuse("discount_rate_pct")


def _npv(rate: float, capex: float, flows: List[float]) -> float:
    return sum(cf / (1.0 + rate) ** n for n, cf in enumerate(flows, start=1)) - capex


def _irr(capex: float, flows: List[float]) -> Optional[float]:
    low, high = -0.99, 10.0
    f_low, f_high = _npv(low, capex, flows), _npv(high, capex, flows)
    if f_low * f_high > 0:
        return None
    for _ in range(200):
        mid = (low + high) / 2.0
        f_mid = _npv(mid, capex, flows)
        low, high, f_low = (mid, high, f_mid) if f_low * f_mid > 0 else (low, mid, f_low)
    return (low + high) / 2.0


def _payback(capex: float, flows: List[float]) -> Optional[float]:
    total = 0.0
    for n, cf in enumerate(flows, start=1):
        if cf > 0 and total + cf >= capex:
            return round(n - 1 + (capex - total) / cf, 2)
        total += cf
    return None


def _yearly(v: Dict[str, Any]):
    """(energy, revenue, om, flows, discount factors): the yearly series of the lifetime."""
    years = v["years"]
    g, e, eo = v["degradation_pct_year"] / 100.0, v["price_escalation_pct_year"] / 100.0, v["om_escalation_pct_year"] / 100.0
    energy = [v["energy_kwh_year"] * (1.0 - g) ** (n - 1) for n in range(1, years + 1)]
    revenue = [en * v["price_kwh"] * (1.0 + e) ** (n - 1) for n, en in enumerate(energy, start=1)]
    om = [v["om_year"] * (1.0 + eo) ** (n - 1) for n in range(1, years + 1)]
    flows = [r - o for r, o in zip(revenue, om)]
    disc = [(1.0 + v["discount_rate_pct"] / 100.0) ** n for n in range(1, years + 1)]
    return energy, revenue, om, flows, disc


def _rows(energy, revenue, om, flows, capex):
    cumulative, rows = 0.0, []
    for n in range(len(flows)):
        cumulative += flows[n]
        rows.append({"year": n + 1, "energy_kwh": round(energy[n], 3), "revenue": round(revenue[n], 2), "om": round(om[n], 2), "cash_flow": round(flows[n], 2), "cumulative": round(cumulative - capex, 2)})
    return rows


def lifetime(energy_kwh_year: float, capex: float, om_year: float, price_kwh: float, years: int, discount_rate_pct: float, degradation_pct_year: float,
             price_escalation_pct_year: float, om_escalation_pct_year: float) -> Dict[str, Any]:
    """The lifetime economics: {rows [{year, energy_kwh, revenue, om, cash_flow, cumulative}], npv, irr_pct (None without a sign change), lcoe, simple_payback_years, discounted_payback_years, tlcc, assumptions, label, status}."""
    values = dict(zip(FIELDS, (energy_kwh_year, capex, om_year, price_kwh, years, discount_rate_pct, degradation_pct_year, price_escalation_pct_year, om_escalation_pct_year)))
    _check(values)
    d = discount_rate_pct / 100.0
    energy, revenue, om, flows, disc = _yearly(values)
    pv_om = sum(o / x for o, x in zip(om, disc))
    pv_energy = sum(en / x for en, x in zip(energy, disc))
    irr = _irr(capex, flows)
    discounted = [cf / x for cf, x in zip(flows, disc)]
    return {"rows": _rows(energy, revenue, om, flows, capex), "npv": round(_npv(d, capex, flows), 2), "irr_pct": None if irr is None else round(100.0 * irr, 3), "lcoe": round((capex + pv_om) / pv_energy, 6),
            "simple_payback_years": _payback(capex, flows), "discounted_payback_years": _payback(capex, discounted), "tlcc": round(capex + pv_om, 2),
            "assumptions": [text("economics_assumptions")], "label": LABEL, "status": STATUS}
