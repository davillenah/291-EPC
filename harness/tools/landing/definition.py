"""The project definition of the landing page (ADR-0054, tranche 1): what the page does with a project of the new flow.

A project of the new flow carries the `definition` answers (`definition.flow` = `definition`). The page creates it in the Definition state and **does not run it**: the loads and the engine inputs
it built are stored with the other inputs. `Ready` checks the whole form at once (every missing or wrong item of every discipline in one answer, in English and Spanish), has the requester complete
the definition and only then starts the run. Nothing here calculates; what the person does not know is `definition.unknown` and is carried, never filled.
"""
import json

FLOW = "definition.flow"
LOADS, ENGINE_INPUTS = "loads/loads.json", "engine_inputs.json"
TEXTS = {
    "pv_missing": ("Missing: {detail}", "Falta: {detail}"), "pv_range": ("Out of range or not allowed: {detail}", "Fuera de rango o no permitido: {detail}"),
    "pv_number": ("Not a number: {detail}", "No es un número: {detail}"), "pv_timezone": ("The time zone is needed: {detail}", "Hace falta la zona horaria: {detail}"),
    "pvgis": ("PVGIS did not answer: {detail}", "PVGIS no respondió: {detail}"), "pv_needs_electrical": ("The photovoltaic project needs the electrical discipline", "El proyecto fotovoltaico necesita la disciplina eléctrica"),
    "no_rooms": ("The building has no rooms", "El edificio no tiene ambientes"), "definition_missing": ("The definition needs: {detail}", "La definición necesita: {detail}"),
    "form": ("{detail}", "{detail}")}
PV_NEEDS = ("definition.connection_type", "definition.structural_intent.scope")        # asked of every photovoltaic project of the new flow (it may answer Unknown)


def new_flow(flat):
    """True when the answers are those of a project of the new flow."""
    return flat.get(FLOW) == "definition"


def _text(code, detail):
    en, es = TEXTS.get(code, ("{code}: {detail}", "{code}: {detail}"))
    return {"en": en.format(code=code, detail=detail), "es": es.format(code=code, detail=detail)}


def _items(discipline, result):
    """The problems of one discipline result as [{discipline, code, detail, text}]: every problem the check found, not only the first."""
    problems = result.get("problems") or ([result["problem"]] if result.get("problem") else [])
    out = [{"discipline": discipline, "code": p["code"], "detail": p.get("detail", ""), "text": _text(p["code"], p.get("detail", ""))} for p in problems]
    return out + [{"discipline": discipline, "code": "form", "detail": e, "text": _text("form", e)} for e in result.get("errors") or []]


def gaps(results, flat, selected):
    """Everything that is still missing or wrong, in one list: the problems of every discipline and what the definition asks of a photovoltaic project (the connection type and the structural scope;
    each may be answered Unknown)."""
    out = [i for d, r in results.items() if r.get("state") == "invalid" for i in _items(d, r)]
    unknown = set(_listed(flat, "definition.unknown"))
    asked = [p for p in PV_NEEDS if "pv" in selected and flat.get(p) in (None, "") and p not in unknown]
    return out + [{"discipline": "definition", "code": "definition_missing", "detail": p, "text": _text("definition_missing", p)} for p in asked]


def _listed(flat, key):
    value = flat.get(key) or []
    return [x.strip() for x in value.split(",") if x.strip()] if isinstance(value, str) else list(value)


def definition_report(results, flat, selected):
    """What the page shows of the definition: what is still missing, and what the person marked Unknown or Not applicable."""
    return {"new_flow": True, "problems": gaps(results, flat, selected), "unknown": _listed(flat, "definition.unknown"), "not_applicable": _listed(flat, "definition.not_applicable")}


def store_run_data(store, data):
    """The loads and the engine inputs the form built, kept with the other inputs of the project until the definition is complete; None (no job: the run waits)."""
    store.write_input(LOADS, json.dumps(data["loads"], indent=1, sort_keys=True))
    store.write_input(ENGINE_INPUTS, json.dumps(data["inputs"], indent=1, sort_keys=True))
    return None


def read_run_data(folder):
    """(loads, engine inputs) stored by `store_run_data`, or None when the project has none."""
    base = folder / "inputs"
    if not ((base / LOADS).is_file() and (base / ENGINE_INPUTS).is_file()):
        return None
    return json.loads((base / LOADS).read_text(encoding="utf-8")), json.loads((base / ENGINE_INPUTS).read_text(encoding="utf-8"))
