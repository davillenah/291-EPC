"""Audibility of the alarm sounders: the level at a distance and the distance for a required level (research-derived, pending verification).

Free-field spherical spreading: L(d) = L(1 m) - 20 log10(d) (6 dB per doubling of the distance); the walls, doors and the room acoustics are NOT modelled, so the distance is an upper bound for the same level in
a real building (an extra attenuation in dB can be given). The required level (above the ambient, a minimum, a sleeping-area value) comes from the standard and the project: arguments. Pure functions.
"""
import math
from typing import Any, Dict, Optional

from epc_fire_detection.reference import number, tag


def level_at_distance(level_at_1m_db: float, distance_m: float, extra_attenuation_db: float = 0.0) -> float:
    """The sound level (dB) at `distance_m` (not under 1 m) from a sounder of `level_at_1m_db` at 1 m, with an extra attenuation (doors, walls) in dB."""
    level, d, extra = number(level_at_1m_db, "level_at_1m_db"), number(distance_m, "distance_m", positive=True), number(extra_attenuation_db, "extra_attenuation_db", non_negative=True)
    return round(level - 20.0 * math.log10(max(d, 1.0)) - extra, 3)


def distance_for_level(level_at_1m_db: float, required_db: float, extra_attenuation_db: float = 0.0) -> float:
    """The distance (m) at which the level falls to `required_db`: d = 10^((L1 - required - extra) / 20); at least 1 m when the sounder is loud enough at 1 m, else 0."""
    level, req, extra = number(level_at_1m_db, "level_at_1m_db"), number(required_db, "required_db"), number(extra_attenuation_db, "extra_attenuation_db", non_negative=True)
    margin = level - req - extra
    return round(10.0 ** (margin / 20.0), 3) if margin >= 0 else 0.0


def required_level_db(ambient_db: float, margin_above_ambient_db: float, minimum_db: Optional[float] = None) -> float:
    """The level a sounder must reach at the listener: the ambient plus the margin, and not below `minimum_db` when the standard gives one."""
    amb, margin = number(ambient_db, "ambient_db"), number(margin_above_ambient_db, "margin_above_ambient_db", non_negative=True)
    base = amb + margin
    return round(base if minimum_db is None else max(base, number(minimum_db, "minimum_db")), 3)


def audibility_check(level_at_1m_db: float, farthest_listener_m: float, required_db: float, extra_attenuation_db: float = 0.0) -> Dict[str, Any]:
    """{level_db, required_db, ok, margin_db, max_distance_m} for the farthest listener of a sounder."""
    level = level_at_distance(level_at_1m_db, farthest_listener_m, extra_attenuation_db)
    req = number(required_db, "required_db")
    return tag({"level_db": level, "required_db": req, "margin_db": round(level - req, 3), "ok": level >= req, "max_distance_m": distance_for_level(level_at_1m_db, req, extra_attenuation_db),
                "assumption": "free-field spreading; walls and room acoustics are not modelled"})
