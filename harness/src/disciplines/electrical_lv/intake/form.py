"""Guided-form answers (PRD section 11): validation against intake_answers.schema.json.

D24: the earthing scheme and the available short-circuit level are mandatory. A missing one is an
explicit error, never a default.
"""
from disciplines.electrical_lv.intake.schema_check import load_schema, validate

CRITICAL = (
    ("earthing_system", "earthing scheme (TT, TN or IT)"),
    ("short_circuit_level", "available short-circuit level with its origin"),
)


class IntakeError(ValueError):
    """The answers cannot become a project profile; `errors` lists every reason."""

    def __init__(self, errors):
        super().__init__("; ".join(errors))
        self.errors = list(errors)


def critical_errors(answers):
    """D24 errors for missing critical supply data (empty when both are present)."""
    supply = answers.get("supply") if isinstance(answers, dict) else None
    supply = supply if isinstance(supply, dict) else {}
    return [f"supply.{key}: D24 {label} is mandatory and has no default" for key, label in CRITICAL if supply.get(key) in (None, "", {})]


IDENTIFICATION = ("project_code", "language", "client.name", "site.address")      # what identifies the project: never unknown or not applicable (ADR-0054, OD-10)


def _value_at(answers, path):
    """The value of a dotted path in the answers, or None when it is absent."""
    node = answers
    for part in path.split("."):
        if not isinstance(node, dict) or part not in node:
            return None
        node = node[part]
    return node


def _path_error(answers, kind, path):
    """The reason one listed path is incoherent (identification field, or it holds a value), or None."""
    if path in IDENTIFICATION:
        return f"definition.{kind}: {path} identifies the project and cannot be {kind.replace('_', ' ')}"
    if _value_at(answers, path) not in (None, "", {}):
        return f"definition.{kind}: {path} is listed but a value was given"
    return None


def _listed(definition, kind):
    """The strings of a list of the section; [] when it is absent or not a list (the schema reports that)."""
    value = definition.get(kind)
    return [p for p in value if isinstance(p, str)] if isinstance(value, list) else []


def definition_errors(answers):
    """Coherence of the `definition` section (ADR-0054): a field listed as unknown or not applicable holds no value, is not listed twice and is not an identification field."""
    definition = answers.get("definition") if isinstance(answers, dict) else None
    if not isinstance(definition, dict):
        return []
    unknown, na = _listed(definition, "unknown"), _listed(definition, "not_applicable")
    errors = [_path_error(answers, kind, path) for kind, paths in (("unknown", unknown), ("not_applicable", na)) for path in paths]
    errors += [f"definition: {p} is listed as unknown and as not applicable" for p in unknown if p in na]
    return [e for e in errors if e]


def validate_answers(answers):
    """All errors of the answers: D24 data first, then the schema (without repeating a D24 field), then the coherence of the definition section."""
    errors = critical_errors(answers)
    flagged = tuple(e.split(":")[0] for e in errors)
    schema_errors = [e for e in validate(answers, load_schema("intake_answers.schema.json")) if not e.startswith(flagged)]
    return errors + schema_errors + definition_errors(answers)


def check_answers(answers):
    """Return the answers when valid, otherwise raise IntakeError."""
    errors = validate_answers(answers)
    if errors:
        raise IntakeError(errors)
    return answers
