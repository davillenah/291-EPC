"""Thermal movement of a long structure: delta L = alpha L delta T and the expansion joints it asks for (research-derived, pending verification).

The coefficients are in `data/structures_reference.json` (secondary pages); the temperature swing and the movement one joint can take are INPUTS.
"""
import math
from typing import Any, Dict

from epc_structures.reference import choice, number, reference, tag


def expansion(length_m: float, temperature_swing_k: float, material: str) -> Dict[str, Any]:
    """{alpha_per_k, expansion_mm}: the free change of length of a run of `length_m` for a swing of `temperature_swing_k` (kelvin) in `material`."""
    table = reference()["thermal_expansion_per_k"]
    alpha = table[choice(material, "material", table)]["value"]
    length, swing = number(length_m, "length_m", positive=True), number(temperature_swing_k, "temperature_swing_k", positive=True)
    return tag({"material": material, "alpha_per_k": alpha, "length_m": length, "temperature_swing_k": swing, "expansion_mm": round(alpha * length * swing * 1000.0, 3)})


def joints_needed(expansion_mm: float, movement_per_joint_mm: float) -> Dict[str, Any]:
    """The expansion joints a run needs when one joint takes `movement_per_joint_mm`, and the length of run between joints for the run it was given."""
    total, per = number(expansion_mm, "expansion_mm", non_negative=True), number(movement_per_joint_mm, "movement_per_joint_mm", positive=True)
    return tag({"joints": int(math.ceil(total / per)) if total > 0 else 0, "movement_per_joint_mm": per, "expansion_mm": total})
