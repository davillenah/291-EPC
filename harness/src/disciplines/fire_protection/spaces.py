"""The building and space data model of the fire protection discipline (FDA-02): floors with spaces, what a detection design needs to know about each space, and its checks.

A space is a rectangular room (length and width in metres) with its use, ceiling height and type, the environment tags that decide the detector technology and the zone it belongs to. Polygonal rooms, voids above and
below the ceiling and the escape routes are not in this first model (FDA-02 left, FDA-06, FDA-08). Every problem is reported in English and Spanish with the path of the datum. The module reads nothing and writes
nothing: the caller passes the data (ADR-0038). No norm value is here.
"""
from typing import Any, Dict, List

CEILING_TYPES = ("flat", "sloped", "beamed", "coffered")
ENVIRONMENTS = ("cooking", "steam", "dust", "vehicle_exhaust", "high_temperature", "smoking", "high_airflow", "hazardous_area", "humid", "corrosive")
DETECTORS = ("smoke", "heat")
STANDARDS = ("nfpa72", "bs5839_1")

TEXT = {
    "not_object": ("{path} must be an object", "{path} debe ser un objeto"),
    "missing": ("{path} is missing", "falta {path}"),
    "not_list": ("{path} must be a non-empty list", "{path} debe ser una lista no vacía"),
    "number": ("{path} must be a number above 0", "{path} debe ser un número mayor que 0"),
    "choice": ("{path} must be one of {options}", "{path} debe ser uno de {options}"),
    "duplicate": ("{path}: the id {value!r} is used twice", "{path}: el id {value!r} está repetido"),
    "text": ("{path} must be a non-empty text", "{path} debe ser un texto no vacío"),
}


def _problem(code: str, path: str, **params) -> Dict[str, str]:
    en, es = TEXT[code]
    return {"path": path, "en": en.format(path=path, **params), "es": es.format(path=path, **params)}


def _positive(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and value > 0 and value == value and value != float("inf")


def _space_texts_and_numbers(space: Dict[str, Any], path: str) -> List[Dict[str, str]]:
    out = [_problem("text", f"{path}.{key}") for key in ("id", "name") if not (isinstance(space.get(key), str) and space[key].strip())]
    return out + [_problem("number", f"{path}.{key}") for key in ("length_m", "width_m", "ceiling_height_m") if not _positive(space.get(key))]


def _space_choices(space: Dict[str, Any], path: str) -> List[Dict[str, str]]:
    out = []
    if space.get("ceiling_type", "flat") not in CEILING_TYPES:
        out.append(_problem("choice", f"{path}.ceiling_type", options=", ".join(CEILING_TYPES)))
    env = space.get("environment", [])
    if not isinstance(env, list) or any(e not in ENVIRONMENTS for e in env):
        out.append(_problem("choice", f"{path}.environment", options=", ".join(ENVIRONMENTS)))
    if space.get("detector") is not None and space["detector"] not in DETECTORS:
        out.append(_problem("choice", f"{path}.detector", options=", ".join(DETECTORS)))
    return out


def _check_space(space: Any, path: str) -> List[Dict[str, str]]:
    if not isinstance(space, dict):
        return [_problem("not_object", path)]
    return _space_texts_and_numbers(space, path) + _space_choices(space, path)


def _floor_id_problem(floor: Dict[str, Any], path: str, seen_floors: set) -> List[Dict[str, str]]:
    if not (isinstance(floor.get("id"), str) and floor["id"].strip()):
        return [_problem("text", f"{path}.id")]
    if floor["id"] in seen_floors:
        return [_problem("duplicate", f"{path}.id", value=floor["id"])]
    return []


def _floor_spaces(floor: Dict[str, Any], spaces: List[Any], path: str, seen_spaces: set) -> List[Dict[str, str]]:
    out = []
    for j, space in enumerate(spaces):
        out += _check_space(space, f"{path}.spaces[{j}]")
        key = (floor.get("id"), space.get("id")) if isinstance(space, dict) else None
        if key and key[1] and key in seen_spaces:
            out.append(_problem("duplicate", f"{path}.spaces[{j}].id", value=space["id"]))
        seen_spaces.add(key)
    return out


def _check_floor(floor: Any, path: str, seen_floors: set, seen_spaces: set) -> List[Dict[str, str]]:
    if not isinstance(floor, dict):
        return [_problem("not_object", path)]
    out = _floor_id_problem(floor, path, seen_floors)
    seen_floors.add(floor.get("id"))
    spaces = floor.get("spaces")
    if not isinstance(spaces, list) or not spaces:
        return out + [_problem("not_list", f"{path}.spaces")]
    return out + _floor_spaces(floor, spaces, path, seen_spaces)


def check_building(data: Any) -> List[Dict[str, str]]:
    """The problems of a building description, each {path, en, es}; empty when the model is sound."""
    if not isinstance(data, dict):
        return [_problem("not_object", "building")]
    out: List[Dict[str, str]] = []
    if data.get("standard") not in STANDARDS:
        out.append(_problem("choice", "standard", options=", ".join(STANDARDS)))
    floors = data.get("floors")
    if not isinstance(floors, list) or not floors:
        return out + [_problem("not_list", "floors")]
    seen_floors: set = set()
    seen_spaces: set = set()
    for i, floor in enumerate(floors):
        out += _check_floor(floor, f"floors[{i}]", seen_floors, seen_spaces)
    return out


def spaces_of(data: Dict[str, Any]) -> List[Dict[str, Any]]:
    """The spaces of a checked building as flat records: id `<floor>/<space>`, the floor, and every datum of the space with its defaults (flat ceiling, no environment tags, zone Z1)."""
    out = []
    for floor in data["floors"]:
        for s in floor["spaces"]:
            out.append({"id": f"{floor['id']}/{s['id']}", "floor": floor["id"], "space": s["id"], "name": s["name"], "use": s.get("use"), "length_m": float(s["length_m"]), "width_m": float(s["width_m"]),
                        "ceiling_height_m": float(s["ceiling_height_m"]), "ceiling_type": s.get("ceiling_type", "flat"), "environment": list(s.get("environment", [])), "zone": s.get("zone", "Z1"),
                        "sleeping": bool(s.get("sleeping", False)), "detector": s.get("detector"), "heat_class": s.get("heat_class", "other"), "coverage": s.get("coverage")})
    return out
