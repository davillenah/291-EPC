"""Guide to the `engine_inputs` of a run (SIM-05, AUD-05): which sections exist, what each is for, and a check of the sections a caller gives.

`engine_inputs` is the object an agent or a form hands to `run_pipeline`. Before this guide nothing listed its sections: a section name that no stage reads
was ignored without a word, and the sections of the engines that the stages call (receptacles, HVAC, bill of quantities, RFQ...) were known only from the code.
The catalogue is data (`harness/config/disciplines/electrical_lv_engine_inputs.json`); a test fails when a stage reads a section that the catalogue does not
list. The guide holds no engineering value and invents no default: it describes and checks the shape.

  sections()                     every section: id, type, stages, purpose in English and Spanish, when it is needed, related engine (and whether the section is exactly the input of that engine)
  describe(section_id)           one section, or None
  questions(section_id)          the questions to ask for a section: one per field (bilingual, type, required), for the sections that list their fields
  check(engine_inputs)           problems of what a caller gave: an unknown section, a section of the wrong type, two ways to give the same thing, a missing
                                 required field or a field of the wrong type (only for the sections that list their fields)
"""
import json
from pathlib import Path

CATALOGUE = Path(__file__).resolve().parents[4] / "config" / "disciplines" / "electrical_lv_engine_inputs.json"
PYTHON_TYPES = {"object": dict, "array": list, "boolean": bool}
# Sections that are derived from another one: giving both is refused by `run_pipeline` (platform api run.py), so the guide says it before the run.
DERIVED = (("building", "lighting"), ("building", "special_locations"))


def sections():
    """The catalogue: a list of dicts (id, type, stages, purpose {en, es}, needed_when, optional related_engine, fields and example)."""
    return json.loads(CATALOGUE.read_text(encoding="utf-8"))["sections"]


def describe(section_id):
    """One section of the catalogue, or None when the pipeline reads no such section."""
    return next((s for s in sections() if s["id"] == section_id), None)


FIELD_TYPES = {"any": (object,), "string": (str,), "number": (int, float), "integer": (int,), "array": (list,), "object": (dict,), "date": (str,), "boolean": (bool,)}


def questions(section_id):
    """The questions of a section, one per field: [{field, type, required, question {en, es}}]; None when the section lists no fields yet (ask the person from `purpose`)."""
    section = describe(section_id)
    if section is None or "fields" not in section:
        return None
    return [{"field": f["name"], "type": f["type"], "required": f["required"], "question": f["question"]} for f in section["fields"]]


def _problem(code, section, en, es):
    return {"code": code, "section": section, "message": en, "i18n": {"es": {"message": es}}}


def _section_type_problems(engine_inputs, known):
    """Unknown sections and sections of the wrong type, in the order of the section names."""
    out = []
    for name in sorted(engine_inputs):
        section = known.get(name)
        if section is None:
            out.append(_problem("unknown_section", name, f"engine_inputs.{name}: no stage reads this section; it would be ignored (see the guide for the list).",
                                f"engine_inputs.{name}: ninguna etapa lee esta seccion; se ignoraria (ver la guia para la lista)."))
            continue
        want = PYTHON_TYPES[section["type"]]
        value = engine_inputs[name]
        if not isinstance(value, want) or (want is dict and not value and name not in ("documents",)):
            out.append(_problem("wrong_type", name, f"engine_inputs.{name} must be a non-empty {section['type']}.", f"engine_inputs.{name} debe ser {section['type']} no vacio."))
    return out


def _section_content_problems(engine_inputs, known):
    """The problems inside the sections: fields of an object section, required keys of the items of a list section."""
    out = []
    for name, value in engine_inputs.items():
        if name in known and isinstance(value, PYTHON_TYPES[known[name]["type"]]) and known[name]["type"] == "object":
            out += _field_problems(name, value, known[name])
        if name in known and "item_required" in known[name] and isinstance(value, list):
            out += _item_problems(name, value, known[name])
    return out


def _derived_problems(engine_inputs):
    return [_problem("derived_twice", derived, f"engine_inputs has both `{source}` and `{derived}`: the `{derived}` section is derived from `{source}`.",
                     f"engine_inputs tiene `{source}` y `{derived}`: la seccion `{derived}` se deriva de `{source}`.")
            for source, derived in DERIVED if source in engine_inputs and derived in engine_inputs]


def check(engine_inputs):
    """Problems of an `engine_inputs` object, each with a code, the section and its message in English (`message`) and Spanish (`i18n.es.message`).

    Empty when the object is sound. It never changes the object and never reads a file; the values inside a section are checked by the stage that reads them
    (and by the schema of its engine, `epc_engine_schema`)."""
    if engine_inputs is None:
        return []
    if not isinstance(engine_inputs, dict):
        return [_problem("not_an_object", "", "engine_inputs must be an object of sections.", "engine_inputs debe ser un objeto de secciones.")]
    known = {s["id"]: s for s in sections()}
    return _section_type_problems(engine_inputs, known) + _section_content_problems(engine_inputs, known) + _derived_problems(engine_inputs)


def _typed(value, kind):
    """True when `value` is of the field type (a bool is never a number; a date is text of the form YYYY-MM-DD)."""
    if isinstance(value, bool) and kind != "boolean":
        return False
    if not isinstance(value, FIELD_TYPES[kind]):
        return False
    return kind != "date" or (len(value) == 10 and value[4] == "-" and value[7] == "-")


def _listed_problems(name, value, section):
    """Missing required fields and fields of the wrong type, for the fields the section lists."""
    out = []
    for field in section.get("fields", []):
        key = field["name"]
        if key not in value:
            if field["required"]:
                out.append(_problem("missing_field", name, f"engine_inputs.{name}.{key}: required. {field['question']['en']}", f"engine_inputs.{name}.{key}: obligatorio. {field['question']['es']}"))
        elif value[key] is not None and not _typed(value[key], field["type"]):
            out.append(_problem("wrong_field_type", name, f"engine_inputs.{name}.{key} must be of type {field['type']}.", f"engine_inputs.{name}.{key} debe ser de tipo {field['type']}."))
    return out


def _closed_problems(name, value, section):
    """Fields a closed section does not list."""
    if not section.get("closed"):
        return []
    known_fields = {field["name"] for field in section.get("fields", [])}
    return [_problem("unknown_field", name, f"engine_inputs.{name}.{key}: the stage refuses unknown inputs ({', '.join(sorted(known_fields))}).", f"engine_inputs.{name}.{key}: la etapa rechaza entradas desconocidas ({', '.join(sorted(known_fields))}).")
            for key in sorted(set(value) - known_fields)]


def _one_of_problems(name, value, section):
    out = []
    for group in section.get("requires_one_of", []):
        if not any(k in value for k in group):
            names = " or ".join(group)
            out.append(_problem("missing_field", name, f"engine_inputs.{name}: one of {names} is required.", f"engine_inputs.{name}: se requiere uno de {names}."))
    return out


def _field_problems(name, value, section):
    """Missing required fields and fields of the wrong type of a section that lists its fields; a field the list does not know is left alone (the stage reads it or ignores it)."""
    return _listed_problems(name, value, section) + _closed_problems(name, value, section) + _key_problems(name, value, section) + _one_of_problems(name, value, section)


def _unknown(name, valid, where):
    return _problem("unknown_field", name, f"engine_inputs.{name}.{where}: not one of the keys the stage reads ({', '.join(valid)}).", f"engine_inputs.{name}.{where}: no es una de las claves que lee la etapa ({', '.join(valid)}).")


def _criteria_ids(path):
    """The criterion ids of the project design-criteria catalogue (the keys `engine_inputs.criteria` may carry)."""
    return sorted(c["id"] for c in json.loads((CATALOGUE.parents[2] / path).read_text(encoding="utf-8"))["criteria"])


def _key_problems(name, value, section):
    """Unknown keys of a map section: the entries of `circuits` (the keys of `mappings.OVERRIDE_KEYS`) and the ids of `criteria` (the design-criteria catalogue)."""
    out = []
    if "entry_keys" in section:
        for load_id, entry in sorted(value.items()):
            if isinstance(entry, dict):
                out += [_unknown(name, section["entry_keys"], f"{load_id}.{k}") for k in sorted(set(entry) - set(section["entry_keys"]))]
    if "keys_from_file" in section:
        valid = _criteria_ids(section["keys_from_file"])
        out += [_unknown(name, valid, k) for k in sorted(set(value) - set(valid))]
    return out


def _item_problems(name, value, section):
    """Items of a list section that lack a key the stage requires (`extra_circuits` rows need a `tag`)."""
    return [_problem("missing_field", name, f"engine_inputs.{name}[{i}].{key}: required.", f"engine_inputs.{name}[{i}].{key}: obligatorio.")
            for i, item in enumerate(value) if isinstance(item, dict) for key in section["item_required"] if not item.get(key)]
