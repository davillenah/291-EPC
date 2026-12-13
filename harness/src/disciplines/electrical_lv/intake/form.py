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


DEFAULT_EARTHING = "TT"      # owner decision 2026-12-13 (ADR-0054, D24 amended): an earthing scheme the person does not give is TT, and the project says so
DEFAULT_EARTHING_ORIGIN = "default TT (owner decision 2026-12-13); not given by the client, confirm on site"


def _keeps_earthing(supply, definition):
    """True when no default applies: a scheme was given, the person said it does not apply, or the plant is off-grid."""
    given = supply.get("earthing_system") not in (None, "")
    return given or "supply.earthing_system" in (definition.get("not_applicable") or []) or definition.get("connection_type") == "off_grid"


def with_defaults(answers):
    """A copy of the answers with the earthing scheme TT when the person gave none (nor marked it not applicable, nor is the plant off-grid): the origin is recorded and the
    field leaves the Unknown list. The short-circuit level has no default."""
    if not isinstance(answers, dict):
        return answers
    supply = answers.get("supply") if isinstance(answers.get("supply"), dict) else {}
    definition = _definition_of(answers)
    path = "supply.earthing_system"
    if _keeps_earthing(supply, definition):
        return answers
    out = dict(answers, supply=dict(supply, earthing_system=DEFAULT_EARTHING, earthing_origin=DEFAULT_EARTHING_ORIGIN))
    if path in (definition.get("unknown") or []):
        out["definition"] = dict(definition, unknown=[p for p in definition["unknown"] if p != path])
    return out


def _definition_of(doc):
    definition = doc.get("definition") if isinstance(doc, dict) else None
    return definition if isinstance(definition, dict) else {}


def _off_grid_gap(doc, definition, path):
    """True for a D24 supply field of an off-grid plant that the project did not give: an off-grid plant has no grid supply, so the field is Not applicable (ADR-0054)."""
    return definition.get("connection_type") == "off_grid" and path in D24_PATHS and _value_at(doc, path) in (None, "", {})


def marked(doc, path):
    """True when a project of the new flow (ADR-0054) marked the field `path` as Unknown or Not applicable in its `definition` section (answers or profile), or when it is a D24 supply
    field that an off-grid plant did not give."""
    definition = _definition_of(doc)
    return path in (definition.get("unknown") or []) or path in (definition.get("not_applicable") or []) or _off_grid_gap(doc, definition, path)


D24_PATHS = tuple(f"supply.{key}" for key, _ in CRITICAL)


def d24_marked(doc):
    """The D24 supply fields (`earthing_system`, `short_circuit_level`) that the project marked as Unknown or Not applicable: they have no value and are not invented."""
    return [key for key, _ in CRITICAL if marked(doc, f"supply.{key}")]


def missing_d24(doc, supply, key):
    """True when the D24 field `key` has no value in `supply` and the project did not mark it Unknown or Not applicable (ADR-0054)."""
    return supply.get(key) in (None, "", {}) and not marked(doc, f"supply.{key}")


def critical_errors(answers):
    """D24 errors for missing critical supply data (empty when both are present). A field the new flow marks Unknown or Not applicable is not an error: it stays empty,
    becomes a finding and blocks approval, never a default (ADR-0054)."""
    supply = answers.get("supply") if isinstance(answers, dict) else None
    supply = supply if isinstance(supply, dict) else {}
    return [f"supply.{key}: D24 {label} is mandatory and has no default" for key, label in CRITICAL if missing_d24(answers, supply, key)]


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


def _schema_errors(answers, flagged):
    """The schema errors of the answers, without a D24 field that was already reported and without the "is required" of a D24 field the project marked Unknown or Not applicable (ADR-0054)."""
    marked_keys = d24_marked(answers)
    exempt = tuple(f"supply.{key}: is required" for key in marked_keys) + (("supply: is required",) if marked_keys else ())
    return [e for e in validate(answers, load_schema("intake_answers.schema.json")) if not e.startswith(flagged) and e not in exempt]


def validate_answers(answers):
    """All errors of the answers: D24 data first, then the schema (without repeating a D24 field), then the coherence of the definition section."""
    answers = with_defaults(answers)
    errors = critical_errors(answers)
    flagged = tuple(e.split(":")[0] for e in errors)
    return errors + _schema_errors(answers, flagged) + definition_errors(answers)


def check_answers(answers):
    """Return the answers when valid, otherwise raise IntakeError."""
    errors = validate_answers(answers)
    if errors:
        raise IntakeError(errors)
    return answers
