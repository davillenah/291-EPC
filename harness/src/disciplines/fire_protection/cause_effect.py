"""The cause-and-effect matrix and the interface list of a fire detection system (FDA-11, research-derived, pending verification).

The matrix says what each cause does to each effect: the causes are the alarms of every detection zone, the manual call points, the faults and the status inputs of other systems; the effects are the outputs the project
lists as interfaces (notification, HVAC shutdown, smoke dampers, door release, lift recall, access control, pressurisation, smoke extraction, BMS, voice evacuation, the alarm receiving centre, the suppression interface as a
SIGNAL only, process shutdown). Each interface has a signal type, an owner, a trigger, a confirmation logic and, when the logic needs a time, the delay the project gives. The fire strategy decides all of it: nothing here
is a norm value and no delay or confirmation is defaulted except `single`. A phased or staged evacuation cannot be derived from the zones alone: it needs the sequence from the fire strategy, so it is reported, not guessed.
Pure functions: no files, no clock.
"""
from typing import Any, Dict, List

SYSTEMS = ("notification", "hvac_shutdown", "smoke_damper", "door_release", "lift_recall", "access_control", "pressurisation", "smoke_extraction", "bms", "voice_evacuation", "arc_transmission",
           "suppression_signal", "process_shutdown", "other")
SIGNALS = ("relay", "loop_module", "network", "dry_contact")
DIRECTIONS = ("output", "input")
TRIGGERS = ("any_alarm", "zones", "manual", "fault")
CONFIRMATIONS = ("single", "coincidence", "verification_delay", "investigation")
STRATEGIES = ("simultaneous", "phased", "staged")
TIMED = ("verification_delay", "investigation")

TEXT = {
    "choice": ("{path} must be one of {options}", "{path} debe ser uno de {options}"),
    "text": ("{path} must be a non-empty text", "{path} debe ser un texto no vacío"),
    "duplicate": ("{path}: the id {value!r} is used twice", "{path}: el id {value!r} está repetido"),
    "zone": ("{path}: the zone {value!r} has no detector in this building", "{path}: la zona {value!r} no tiene detectores en este edificio"),
    "zones_needed": ("{path}: a trigger by zones needs a non-empty list of zones", "{path}: un disparo por zonas necesita una lista no vacía de zonas"),
    "delay": ("{path}: this confirmation needs `delay_s` above 0 from the fire strategy (no default)", "{path}: esta confirmación necesita `delay_s` mayor que 0 de la estrategia de incendio (sin valor por defecto)"),
    "not_list": ("{path} must be a list", "{path} debe ser una lista"),
}


def _problem(code: str, path: str, **params) -> Dict[str, str]:
    en, es = TEXT[code]
    return {"path": path, "en": en.format(path=path, **params), "es": es.format(path=path, **params)}


def _check_texts(item: Dict[str, Any], path: str) -> List[Dict[str, str]]:
    return [_problem("text", f"{path}.{key}") for key in ("id", "owner", "description") if not (isinstance(item.get(key), str) and item[key].strip())]


def _check_choices(item: Dict[str, Any], path: str) -> List[Dict[str, str]]:
    out = []
    for key, options in (("system", SYSTEMS), ("signal", SIGNALS), ("direction", DIRECTIONS), ("trigger", TRIGGERS), ("confirmation", CONFIRMATIONS)):
        if item.get(key, "single" if key == "confirmation" else None) not in options:
            out.append(_problem("choice", f"{path}.{key}", options=", ".join(options)))
    return out


def _check_zones(item: Dict[str, Any], path: str, zones: List[str]) -> List[Dict[str, str]]:
    if item.get("trigger") != "zones":
        return []
    listed = item.get("zones")
    if not (isinstance(listed, list) and listed):
        return [_problem("zones_needed", f"{path}.zones")]
    return [_problem("zone", f"{path}.zones", value=z) for z in listed if z not in zones]


def _check_delay(item: Dict[str, Any], path: str) -> List[Dict[str, str]]:
    delay = item.get("delay_s")
    if item.get("confirmation") in TIMED and not (isinstance(delay, (int, float)) and not isinstance(delay, bool) and delay > 0):
        return [_problem("delay", f"{path}.delay_s")]
    return []


def _check_one(item: Any, path: str, zones: List[str]) -> List[Dict[str, str]]:
    if not isinstance(item, dict):
        return [_problem("text", path)]
    return _check_texts(item, path) + _check_choices(item, path) + _check_zones(item, path, zones) + _check_delay(item, path)


def check_interfaces(interfaces: Any, zones: List[str]) -> List[Dict[str, str]]:
    """The problems of an interface list against the zones of the building, each {path, en, es}; empty when sound."""
    if not isinstance(interfaces, list):
        return [_problem("not_list", "interfaces")]
    out, seen = [], set()
    for i, item in enumerate(interfaces):
        out += _check_one(item, f"interfaces[{i}]", zones)
        ident = item.get("id") if isinstance(item, dict) else None
        if ident in seen:
            out.append(_problem("duplicate", f"interfaces[{i}].id", value=ident))
        seen.add(ident)
    return out


def _active(interface: Dict[str, Any], cause: Dict[str, Any]) -> bool:
    """Whether the interface acts on the cause."""
    trigger = interface["trigger"]
    if cause["kind"] == "zone_alarm":
        return trigger == "any_alarm" or (trigger == "zones" and cause["zone"] in interface.get("zones", []))
    if cause["kind"] == "manual_call_point":
        return trigger in ("any_alarm", "manual")
    if cause["kind"] == "fault":
        return trigger == "fault"
    return False


def _causes(zones: List[str], interfaces: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    causes = [{"id": f"alarm/{z}", "kind": "zone_alarm", "zone": z} for z in zones] + [{"id": "manual_call_point", "kind": "manual_call_point"}, {"id": "fault", "kind": "fault"}]
    return causes + [{"id": f"input/{i['id']}", "kind": "interface_input", "interface": i["id"]} for i in interfaces if i["direction"] == "input"]


def _effects(outputs: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    effects = [{"id": i["id"], "system": i["system"], "signal": i["signal"], "owner": i["owner"], "description": i["description"]} for i in outputs]
    return effects + [{"id": "panel_indication", "system": "panel", "signal": "internal", "owner": "fire_alarm", "description": "indication on the panel and the repeaters"}]


def _cells(causes: List[Dict[str, Any]], outputs: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    cells = []
    for cause in causes:
        for i in outputs:
            if _active(i, cause):
                cells.append({"cause": cause["id"], "effect": i["id"], "action": "activate", "confirmation": i.get("confirmation", "single"), "delay_s": i.get("delay_s")})
        cells.append({"cause": cause["id"], "effect": "panel_indication", "action": "indicate", "confirmation": "single", "delay_s": None})
    return cells


def _sequence_issues(outputs: List[Dict[str, Any]], evacuation_strategy: str) -> List[Dict[str, str]]:
    if evacuation_strategy == "simultaneous":
        return []
    return [{"id": i["id"], "en": f"{i['id']}: a {evacuation_strategy} evacuation needs the zone sequence of the fire strategy and this notification interface lists none: it is not derived from the zones", "es": f"{i['id']}: una evacuación {evacuation_strategy} necesita la secuencia de zonas de la estrategia de incendio y esta interfaz de notificación no lista ninguna: no se deriva de las zonas"}
            for i in outputs if i["system"] in ("notification", "voice_evacuation") and i["trigger"] != "zones"]


def _interface_list(interfaces: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    return [{"id": i["id"], "system": i["system"], "direction": i["direction"], "signal": i["signal"], "owner": i["owner"], "description": i["description"], "trigger": i["trigger"],
             "zones": i.get("zones", []), "confirmation": i.get("confirmation", "single"), "delay_s": i.get("delay_s"), "test_record": "to test at commissioning"} for i in interfaces]


def build_matrix(zones: List[str], interfaces: List[Dict[str, Any]], evacuation_strategy: str) -> Dict[str, Any]:
    """{causes, effects, cells, interface_list, issues}: the matrix of the zones and the output interfaces, and the interface list with an empty test record per line.

    Input interfaces (status signals of other systems) are causes with the effect `panel indication`. With a phased or staged evacuation the notification interfaces must list their zones: a notification
    interface that does not is reported in `issues` (the sequence is the fire strategy's).
    """
    causes = _causes(zones, interfaces)
    outputs = [i for i in interfaces if i["direction"] == "output"]
    return {"causes": causes, "effects": _effects(outputs), "cells": _cells(causes, outputs), "interface_list": _interface_list(interfaces),
            "issues": _sequence_issues(outputs, evacuation_strategy), "evacuation_strategy": evacuation_strategy}
