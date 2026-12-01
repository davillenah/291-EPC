"""The efficiency curve of an inverter in the yield (PV-21) and its weighted efficiencies.

Research-Derived, Pending Verification (`data/inverter_efficiency_reference.json`, registered in `norm_register/inverter_efficiency.json`). The curve is the manufacturer's efficiency (%) against
Pac / Pac_rated, given by the engineer as `{"load_fraction": [...], "efficiency_pct": [...]}`. Between its points the efficiency is interpolated linearly; below the first and above the last the
nearest point is held. AC power solves Pac = Pdc x eta(Pac / Pac_rated) by a fixed number of iterations (same input, same bytes), and the caller limits it to the rating.
"""
import json
from functools import lru_cache
from typing import Any, Dict, List, Mapping, Sequence

from epc_pv import config
from epc_pv.model import PvError

REFERENCE = config.HERE / "data" / "inverter_efficiency_reference.json"
ITERATIONS = 8


@lru_cache(maxsize=None)
def reference() -> Dict[str, Any]:
    """The research-derived reference of the weighted efficiencies and the use of a curve (pending review)."""
    return json.loads(REFERENCE.read_text(encoding="utf-8"))


def _is_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def check(curve: Any) -> List[str]:
    """The reasons a curve cannot be used (empty when it is sound)."""
    if not isinstance(curve, Mapping):
        return ["it must be an object with `load_fraction` and `efficiency_pct`"]
    x, y = curve.get("load_fraction"), curve.get("efficiency_pct")
    if not (isinstance(x, list) and isinstance(y, list) and len(x) == len(y) and len(x) >= 2):
        return ["`load_fraction` and `efficiency_pct` must be lists of the same length, at least 2 points"]
    if not all(_is_number(v) for v in x + y):
        return ["the points must be numbers"]
    out = []
    if any(a >= b for a, b in zip(x, x[1:])) or x[0] <= 0:
        out.append("`load_fraction` must be above 0 and strictly increasing")
    if any(not 0 < v <= 100 for v in y):
        out.append("`efficiency_pct` must be above 0 and at most 100")
    return out


def validate(curve: Any) -> None:
    """Raise `PvError` (English and Spanish) when the curve cannot be used."""
    problems = check(curve)
    if problems:
        raise PvError("err_inverter_curve", detail="; ".join(problems))


def efficiency(load: float, curve: Mapping[str, Sequence[float]]) -> float:
    """The efficiency (fraction) at `load` = Pac / Pac_rated: linear between points, the nearest point held outside."""
    x, y = curve["load_fraction"], curve["efficiency_pct"]
    if load <= x[0]:
        return y[0] / 100.0
    if load >= x[-1]:
        return y[-1] / 100.0
    i = next(k for k in range(1, len(x)) if load <= x[k])
    return (y[i - 1] + (y[i] - y[i - 1]) * (load - x[i - 1]) / (x[i] - x[i - 1])) / 100.0


def ac_w(pdc_w: float, pac0_w: float, curve: Mapping[str, Sequence[float]]) -> float:
    """AC output of one inverter for the DC power at its input, before the rating limit (W, never below 0)."""
    if pdc_w <= 0.0:
        return 0.0
    pac = pdc_w * efficiency(pdc_w / pac0_w, curve)
    for _ in range(ITERATIONS):
        pac = pdc_w * efficiency(pac / pac0_w, curve)
    return pac


def weighted_efficiency(curve: Mapping[str, Sequence[float]], kind: str = "eu") -> Dict[str, Any]:
    """The European (`eu`) or CEC (`cec`) weighted efficiency of a curve, in %: {kind, efficiency_pct, label, status}."""
    ref = reference()
    if kind not in ref["weights"]:
        raise PvError("err_inverter_curve", detail="kind must be one of " + ", ".join(ref["weights"]))
    validate(curve)
    value = sum(w * efficiency(float(load), curve) for load, w in ref["weights"][kind].items()) * 100.0
    return {"kind": kind, "efficiency_pct": round(value, 2), "label": ref["label"], "status": ref["status"]}
