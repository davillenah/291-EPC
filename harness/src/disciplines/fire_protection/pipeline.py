"""The first pipeline of the fire protection discipline (FDA-03): a building description in, detector selection, layouts, zones, power, notification and audibility calculations, schedules, a bill of quantities and the
documents out. Detection only.

Five stages in a fixed order over an in-memory context: spaces check, detector selection, layout and calculations, schedules, documents. Each stage returns `{number, name, status, message, outputs, findings, engine_calls}`
with the same shapes the platform uses (findings follow the project state schema, in English and Spanish), and a stage that is `blocked` stops the run. The discipline calculates nothing itself: the layout and the
calculations are `epc_fire_detection`; this module chooses, assembles and reports. Everything that comes from research is Research-Derived, Pending Verification and says so. The module is pure: no files, no clock;
a run id comes from the caller. It is NOT yet part of the platform's project store, review and issue flow (that needs a platform that serves several disciplines: BACKLOG FDA-20).
"""
import json
from pathlib import Path
from typing import Any, Dict, List

from disciplines.fire_protection import cause_effect as CE
from disciplines.fire_protection import spaces as SP

RULES = Path(__file__).resolve().parents[3] / "config" / "fire_protection" / "detector_selection.json"
LABEL = "Research-Derived, Pending Verification"
ENGINE = "calculation/fire_detection"
FUNCTION = "epc_fire_detection.fire_detection_memorandum"
SLUG = "fire_detection"
NAMES = ("spaces_check", "detector_selection", "layout_and_calculations", "schedules", "cause_and_effect", "documents")


def rules() -> Dict[str, Any]:
    """The detector selection rules (data, pending review)."""
    return json.loads(RULES.read_text(encoding="utf-8"))


def _finding(n: int, run_id: str, field: str, severity: str, en: str, es: str, expected: str, evidence: List[str]) -> Dict[str, Any]:
    return {"id": f"F-{n:04d}", "run_id": run_id, "verifier": "calc-check", "severity": severity, "document": SLUG, "field": field, "value": {"en": en, "es": es}, "expected": expected,
            "clause": "FDA: research-derived, pending verification", "action": "Verify with the standard, the fire strategy and the authority's requirements / Verifique con la norma, la estrategia de incendio y los requisitos de la autoridad.",
            "evidence": evidence, "status": "open"}


def _result(number: int, status: str, message: str, outputs: Dict[str, Any], findings: List[Dict[str, Any]], calls: List[Dict[str, str]] = None) -> Dict[str, Any]:
    return {"number": number, "name": NAMES[number - 1], "status": status, "message": message, "outputs": outputs, "findings": findings, "engine_calls": calls or []}


def stage_spaces(ctx: Dict[str, Any]) -> Dict[str, Any]:
    problems = SP.check_building(ctx["building"])
    if problems:
        findings = [_finding(i, ctx["run_id"], p["path"], "major", p["en"], p["es"], "a building description that fits the model", ["spaces.check_building"]) for i, p in enumerate(problems, start=1)]
        return _result(1, "blocked", f"{len(problems)} problem(s) in the building description", {"problems": problems}, findings)
    ctx["spaces"] = SP.spaces_of(ctx["building"])
    return _result(1, "ok", f"{len(ctx['spaces'])} space(s) on {len(ctx['building']['floors'])} floor(s)", {"spaces": len(ctx["spaces"]), "floors": len(ctx["building"]["floors"])}, [])


def _excluded(space: Dict[str, Any], r: Dict[str, Any]):
    """{id, excluded: {en, es}} when the research could not give the coverage rules of the space, else None."""
    out_ceiling = [c for c in [space["ceiling_type"]] if c in r["not_designed"]["ceiling_types"]]
    out_env = [e for e in space["environment"] if e in r["not_designed"]["environments"]]
    if not (out_ceiling or out_env):
        return None
    what = ", ".join(out_ceiling + out_env)
    return {"id": space["id"], "excluded": {"en": f"{space['id']}: {what}: {r['not_designed']['reason']['en']}", "es": f"{space['id']}: {what}: {r['not_designed']['reason']['es']}"}}


def _choose(space: Dict[str, Any], r: Dict[str, Any]) -> Dict[str, Any]:
    """{id, detector, reason} for a space, or {id, excluded: {en, es}} when the research could not give its coverage rules."""
    excluded = _excluded(space, r)
    if excluded:
        return excluded
    if space["detector"]:
        return {"id": space["id"], "detector": space["detector"], "reason": "given by the designer"}
    heat = [e for e in space["environment"] if e in r["heat_environments"]]
    return {"id": space["id"], "detector": "heat" if heat else r["default_detector"], "reason": ("environment: " + ", ".join(heat)) if heat else "default"}


def _selection_findings(excluded: List[Dict[str, Any]], selected: List[Dict[str, Any]], run_id: str):
    """(findings, detectors by type) of the selection stage."""
    findings = [_finding(i, run_id, f"space/{c['id']}/not_designed", "major", c["excluded"]["en"], c["excluded"]["es"], "a layout by a designer for this space", ["config/fire_protection/detector_selection.json"]) for i, c in enumerate(excluded, start=1)]
    by_type: Dict[str, int] = {}
    for c in selected:
        by_type[c["detector"]] = by_type.get(c["detector"], 0) + 1
    findings.append(_finding(len(findings) + 1, run_id, "detector_selection/rule", "note", f"Detector selection by the rule of the discipline ({LABEL}): {by_type or 'no space'} spaces by type; {len(excluded)} space(s) not designed.",
                             f"Seleccion de detectores por la regla de la disciplina ({LABEL}): espacios por tipo {by_type or 'ninguno'}; {len(excluded)} espacio(s) sin proyectar.", "rule verified by the engineer of record", ["config/fire_protection/detector_selection.json"]))
    return findings, by_type


def stage_selection(ctx: Dict[str, Any]) -> Dict[str, Any]:
    r, run_id = rules(), ctx["run_id"]
    chosen = [_choose(s, r) for s in ctx["spaces"]]
    selected = [c for c in chosen if "detector" in c]
    excluded = [c for c in chosen if "excluded" in c]
    findings, by_type = _selection_findings(excluded, selected, run_id)
    ctx["selection"] = {c["id"]: c for c in selected}
    if not selected:
        return _result(2, "blocked", "no space can be laid out", {"selected": [], "excluded": excluded}, findings)
    return _result(2, "ok", f"{len(selected)} space(s) selected, {len(excluded)} not designed", {"selected": selected, "excluded": excluded, "by_type": by_type}, findings)


def _spec(ctx: Dict[str, Any]) -> Dict[str, Any]:
    b = ctx["building"]
    rooms = [{"id": s["id"], "name": s["name"], "zone": s["zone"], "detector": ctx["selection"][s["id"]]["detector"], "length_m": s["length_m"], "width_m": s["width_m"], "ceiling_height_m": s["ceiling_height_m"],
              "heat_class": s["heat_class"], **({"coverage": s["coverage"]} if s["coverage"] else {})} for s in ctx["spaces"] if s["id"] in ctx["selection"]]
    return {"project": b.get("project"), "standard": b["standard"], "rooms": rooms, **{k: b[k] for k in ("zones", "power", "notification", "audibility") if k in b}}


def _calc_findings(memo: Dict[str, Any], run_id: str, first: int) -> List[Dict[str, Any]]:
    out = []
    for room in memo["results"]["rooms"]:
        if room["coverage"]["height_ok"] is False:
            out.append(_finding(first + len(out), run_id, f"space/{room['id']}/ceiling_height", "major", f"{room['id']}: the ceiling height {room['ceiling_height_m']:g} m is above the limit {room['coverage']['max_ceiling_height_m']:g} m of this detector type: another technology is needed. {LABEL}.",
                                f"{room['id']}: la altura del cielorraso {room['ceiling_height_m']:g} m supera el límite {room['coverage']['max_ceiling_height_m']:g} m de este tipo de detector: se necesita otra tecnología. {LABEL}.", "ceiling height within the detector's limit", [f"engine {FUNCTION}"]))
    for name, ok in memo["summary"]["checks"].items():
        if ok is False and name != "ceiling_heights":
            out.append(_finding(first + len(out), run_id, f"calculation/{name}", "major", f"The {name} check of the memorandum fails. {LABEL}.", f"La verificación de {name} de la memoria no se cumple. {LABEL}.", "every check of the memorandum passes", [f"engine {FUNCTION}"]))
    return out


def stage_layout(ctx: Dict[str, Any]) -> Dict[str, Any]:
    import epc_fire_detection as F
    try:
        memo = F.fire_detection_memorandum(_spec(ctx))
    except F.FireDetectionError as exc:
        f = _finding(1, ctx["run_id"], "layout/refused", "major", f"{exc.en}. {LABEL}.", f"{exc.es}. {LABEL}.", "all the data the calculation needs", [f"engine {FUNCTION}"])
        return _result(3, "blocked", exc.en, {"reason": {"en": exc.en, "es": exc.es}}, [f])
    ctx["memo"] = memo
    s = memo["summary"]
    note = _finding(1, ctx["run_id"], "calculation/memorandum", "note", f"Detection memorandum: {s['detectors']} detector(s); battery {s['battery_ah']} Ah. {LABEL}.", f"Memoria de detección: {s['detectors']} detector(es); batería {s['battery_ah']} Ah. {LABEL}.", "values verified by the engineer of record", [f"engine {FUNCTION}"])
    call = {"engine": ENGINE, "function": FUNCTION, "version": F.__version__}
    return _result(3, "ok", f"{s['detectors']} detector(s) in {len(memo['results']['rooms'])} space(s)", {"memorandum": memo}, [note] + _calc_findings(memo, ctx["run_id"], 2), [call])


def _devices(memo: Dict[str, Any]) -> List[Dict[str, Any]]:
    out, counters = [], {}
    for room in memo["results"]["rooms"]:
        floor = room["id"].split("/")[0]
        for x, y in room["layout"]["positions"]:
            code = "S" if room["detector"] == "smoke" else "H"
            counters[(floor, code)] = counters.get((floor, code), 0) + 1
            out.append({"tag": f"{floor}-{code}{counters[(floor, code)]:03d}", "floor": floor, "space": room["id"], "zone": room["zone"], "type": room["detector"], "x_m": x, "y_m": y})
    return out


def stage_schedules(ctx: Dict[str, Any]) -> Dict[str, Any]:
    memo = ctx["memo"]
    devices = _devices(memo)
    zones: Dict[str, Dict[str, Any]] = {}
    for d in devices:
        z = zones.setdefault(d["zone"], {"zone": d["zone"], "devices": 0, "spaces": set()})
        z["devices"] += 1
        z["spaces"].add(d["space"])
    zone_rows = [{"zone": z["zone"], "devices": z["devices"], "spaces": sorted(z["spaces"])} for z in sorted(zones.values(), key=lambda v: v["zone"])]
    names = {"smoke": "Point smoke detector", "heat": "Point heat detector"}
    counts = memo["results"]["totals"]["detectors_by_type"]
    boq = [{"item_id": f"FDA-{i:03d}", "description": names[t], "unit": "un", "quantity": q} for i, (t, q) in enumerate(sorted(counts.items()), start=1)]
    ctx["schedules"] = {"devices": devices, "zones": zone_rows, "boq": boq}
    return _result(4, "ok", f"{len(devices)} device(s), {len(zone_rows)} zone(s), {len(boq)} BOQ line(s)", ctx["schedules"], [])


def stage_cause_effect(ctx: Dict[str, Any]) -> Dict[str, Any]:
    """FDA-11: the cause-and-effect matrix and the interface list from the interfaces the project gives; without them the stage says so and the run goes on."""
    b, run_id = ctx["building"], ctx["run_id"]
    if b.get("interfaces") is None:
        note = _finding(1, run_id, "cause_effect/not_given", "note", f"No interfaces were given: the cause-and-effect matrix and the interface list are not built; they come from the fire strategy and the interface owners (FDA-11). {LABEL}.",
                        f"No se dieron interfaces: la matriz causa-efecto y la lista de interfaces no se arman; salen de la estrategia de incendio y de los responsables de cada interfaz (FDA-11). {LABEL}.", "interfaces agreed with their owners", ["config/fire_protection/detector_selection.json"])
        return _result(5, "ok", "no interfaces given", {"matrix": None}, [note])
    zones = [z["zone"] for z in ctx["schedules"]["zones"]]
    strategy = b.get("evacuation_strategy")
    problems = CE.check_interfaces(b["interfaces"], zones)
    if strategy not in CE.STRATEGIES:
        problems.append({"path": "evacuation_strategy", "en": f"evacuation_strategy must be one of {', '.join(CE.STRATEGIES)} (it comes from the fire strategy)", "es": f"evacuation_strategy debe ser uno de {', '.join(CE.STRATEGIES)} (sale de la estrategia de incendio)"})
    if problems:
        findings = [_finding(i, run_id, p["path"], "major", p["en"], p["es"], "interfaces that fit the model", ["cause_effect.check_interfaces"]) for i, p in enumerate(problems, start=1)]
        return _result(5, "blocked", f"{len(problems)} problem(s) in the interfaces", {"problems": problems}, findings)
    matrix = CE.build_matrix(zones, b["interfaces"], strategy)
    ctx["matrix"] = matrix
    findings = [_finding(i, run_id, f"cause_effect/{x['id']}/evacuation_sequence", "major", x["en"], x["es"], "the zone sequence of the fire strategy", ["cause_effect.build_matrix"]) for i, x in enumerate(matrix["issues"], start=1)]
    findings.append(_finding(len(findings) + 1, run_id, "cause_effect/matrix", "note", f"Cause-and-effect matrix: {len(matrix['causes'])} cause(s), {len(matrix['effects'])} effect(s), {len(matrix['cells'])} cell(s), {len(matrix['interface_list'])} interface(s) to test at commissioning; evacuation {strategy}. {LABEL}.",
                             f"Matriz causa-efecto: {len(matrix['causes'])} causa(s), {len(matrix['effects'])} efecto(s), {len(matrix['cells'])} celda(s), {len(matrix['interface_list'])} interfaz(ces) a ensayar en la puesta en marcha; evacuación {strategy}. {LABEL}.", "matrix agreed with the fire engineer, the interface owners and the authority", ["cause_effect.build_matrix"]))
    return _result(5, "ok", f"{len(matrix['cells'])} cell(s), {len(matrix['interface_list'])} interface(s)", {"matrix": matrix}, findings)


def _matrix_report(matrix: Dict[str, Any], project: Any) -> Dict[str, Any]:
    by = {(c["cause"], c["effect"]): c for c in matrix["cells"]}

    def cell(cause: str, effect: str) -> str:
        c = by.get((cause, effect))
        if c is None:
            return ""
        extra = "" if c["confirmation"] == "single" else f" ({c['confirmation']}{'' if c['delay_s'] is None else ' ' + str(c['delay_s']) + ' s'})"
        return c["action"] + extra
    columns = ["cause"] + [e["id"] for e in matrix["effects"]]
    rows = [[c["id"]] + [cell(c["id"], e["id"]) for e in matrix["effects"]] for c in matrix["causes"]]
    return {"title": "Cause-and-effect matrix", "subtitle": project, "blocks": [{"type": "p", "text": f"{LABEL}. Evacuation strategy: {matrix['evacuation_strategy']}. Agree it with the fire engineer, the interface owners and the authority."}, _table(columns, rows)]}


def _interfaces_report(matrix: Dict[str, Any], project: Any) -> Dict[str, Any]:
    rows = [[i["id"], i["system"], i["direction"], i["signal"], i["owner"], i["trigger"], ", ".join(i["zones"]), i["confirmation"], i["delay_s"], i["description"], i["test_record"]] for i in matrix["interface_list"]]
    return {"title": "Interface list", "subtitle": project, "blocks": [{"type": "p", "text": f"{LABEL}. Suppression interfaces are signals only: suppression is a later workstream."},
                                                                      _table(["id", "system", "direction", "signal", "owner", "trigger", "zones", "confirmation", "delay_s", "description", "test record"], rows)]}


def _table(columns: List[str], rows: List[List[Any]]) -> Dict[str, Any]:
    return {"type": "table", "columns": columns, "rows": [[("" if v is None else v) for v in r] for r in rows]}


def _memo_optional(r: Dict[str, Any]) -> List[Dict[str, Any]]:
    """The blocks of the sections that exist only when their result does (zones, battery, notification, audibility), in order."""
    blocks: List[Dict[str, Any]] = []
    if r["zones"]:
        blocks += [{"type": "h", "text": "2. Zones"}, _table(["zone", "area_m2", "ok"], [[z, v["area_m2"], "yes" if v["ok"] else "no"] for z, v in r["zones"]["zones"].items()])]
    if r["battery"]:
        blocks += [{"type": "h", "text": "3. Battery"}, {"type": "p", "text": f"Capacity {r['battery']['capacity_ah']} Ah (standby {r['battery']['standby_ah']} Ah, alarm {r['battery']['alarm_ah']} Ah, factor {r['battery']['ageing_factor']})."}]
    if r["notification"]:
        blocks += [{"type": "h", "text": "4. Notification circuits"}, _table(["circuit", "drop_v", "drop_pct", "end_voltage_v", "ok"], [[c["id"], c["drop_v"], c["drop_pct"], c["end_voltage_v"], "yes" if c["ok"] else "no"] for c in r["notification"]["circuits"]])]
    if r["audibility"]:
        a = r["audibility"]
        blocks += [{"type": "h", "text": "5. Audibility"}, {"type": "p", "text": f"Level at the farthest listener {a['level_db']} dB against {a['required_db']} dB required: {'ok' if a['ok'] else 'does not comply'}."}]
    return blocks


def _memo_report(memo: Dict[str, Any], project: Any) -> Dict[str, Any]:
    r, s = memo["results"], memo["summary"]
    blocks = [{"type": "p", "text": f"{LABEL}. {memo['assumptions'][0]['en']}"}, {"type": "h", "text": "1. Spaces and detector layout"},
              _table(["space", "detector", "length_m", "width_m", "height_m", "detectors", "max_distance_m"], [[x["id"], x["detector"], x["length_m"], x["width_m"], x["ceiling_height_m"], x["layout"]["count"], x["layout"]["max_distance_m"]] for x in r["rooms"]]),
              {"type": "p", "text": f"{s['detectors']} detector(s): {r['totals']['detectors_by_type']}."}]
    blocks += _memo_optional(r)
    blocks += [{"type": "h", "text": "Warnings"}, {"type": "bullets", "items": memo["warnings"]}, {"type": "h", "text": "Not obtained by the research (inputs of the project)"}, {"type": "bullets", "items": [n["en"] for n in memo["not_obtained"]]},
               {"type": "h", "text": "Sources"}, {"type": "bullets", "items": memo["sources"]}]
    return {"title": "Fire detection calculation memorandum", "subtitle": project, "blocks": blocks}


def stage_documents(ctx: Dict[str, Any]) -> Dict[str, Any]:
    memo, sch, project = ctx["memo"], ctx["schedules"], ctx["building"].get("project")
    docs = {
        "fire_detection_memorandum": {"document": "fire_detection_memorandum", "status": "draft", "label": LABEL, "result": memo, "report": _memo_report(memo, project)},
        "device_schedule": {"document": "device_schedule", "status": "draft", "label": LABEL, "report": {"title": "Detector schedule", "subtitle": project, "blocks": [_table(["tag", "space", "zone", "type", "x_m", "y_m"], [[d["tag"], d["space"], d["zone"], d["type"], d["x_m"], d["y_m"]] for d in sch["devices"]])]}},
        "zone_schedule": {"document": "zone_schedule", "status": "draft", "label": LABEL, "report": {"title": "Zone schedule", "subtitle": project, "blocks": [_table(["zone", "devices", "spaces"], [[z["zone"], z["devices"], ", ".join(z["spaces"])] for z in sch["zones"]])]}},
        "boq": {"document": "boq", "status": "draft", "label": LABEL, "items": sch["boq"], "report": {"title": "Bill of quantities: detection", "subtitle": project, "blocks": [_table(["item", "description", "unit", "quantity"], [[b["item_id"], b["description"], b["unit"], b["quantity"]] for b in sch["boq"]])]}},
    }
    if ctx.get("matrix"):
        docs["cause_effect_matrix"] = {"document": "cause_effect_matrix", "status": "draft", "label": LABEL, "result": ctx["matrix"], "report": _matrix_report(ctx["matrix"], project)}
        docs["interface_list"] = {"document": "interface_list", "status": "draft", "label": LABEL, "items": ctx["matrix"]["interface_list"], "report": _interfaces_report(ctx["matrix"], project)}
    ctx["documents"] = docs
    return _result(6, "ok", f"{len(docs)} document(s) in draft", {"documents": sorted(docs)}, [])


STAGES = (stage_spaces, stage_selection, stage_layout, stage_schedules, stage_cause_effect, stage_documents)


def run(building: Dict[str, Any], *, run_id: str = "run-1") -> Dict[str, Any]:
    """The run over `building` (see `spaces.py`): {run_id, results: [stage results], summary, documents}. A `blocked` stage stops the run. Same input and run id give the same output."""
    ctx: Dict[str, Any] = {"building": building, "run_id": run_id}
    results = []
    for stage in STAGES:
        res = stage(ctx)
        results.append(res)
        if res["status"] in ("blocked", "failed"):
            break
    findings = [f for r in results for f in r["findings"]]
    by_severity: Dict[str, int] = {}
    for f in findings:
        by_severity[f["severity"]] = by_severity.get(f["severity"], 0) + 1
    memo = ctx.get("memo")
    summary = {"stopped_at": next((r["number"] for r in results if r["status"] != "ok"), None), "stages_run": len(results), "findings": by_severity, "detectors": (memo or {}).get("summary", {}).get("detectors"),
               "label": LABEL, "status": "draft"}
    return {"run_id": run_id, "results": results, "summary": summary, "documents": ctx.get("documents", {})}
