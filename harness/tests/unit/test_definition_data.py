"""ADR-0054, tranche 1, slice S3: the optional `definition` section of the intake answers and the project profile.

It is additive: answers without it validate, build the same profile and open no definition (the old flow is untouched). With it, `epc init` stops the
project in the Definition state. Nothing here uses the section yet (unknown, connection type and structural intent behave in later slices).
"""
import copy
import json
import tempfile
import unittest
from pathlib import Path

import test_ssot_wired_pipeline as S

from disciplines.electrical_lv.intake.form import definition_errors, validate_answers
from disciplines.electrical_lv.intake.profile import build_profile
from disciplines.electrical_lv.intake.schema_check import load_schema, validate
from epc_platform import api

CLOCK = lambda: "2026-01-01T00:00:00Z"  # noqa: E731
ORC = {"role": "orchestrator", "id": "o1"}
DEFINITION = {"flow": "definition", "connection_type": "off_grid", "unknown": ["supply.source", "client.contact"], "not_applicable": ["criteria.exceptions"],
              "structural_intent": {"scope": "analysis_only", "inputs_by": ["client"], "approver": ["external_structural_engineer"], "notes": "an external engineer will check the roof"}}


def answers_with(definition=None, **extra):
    out = copy.deepcopy(S.ANSWERS)
    out.pop("supply", None) if extra.get("drop_supply") else None
    if definition is not None:
        out["definition"] = copy.deepcopy(definition)
    return out


class SchemaTests(unittest.TestCase):
    def errors(self, definition):
        return [e for e in validate(answers_with(definition), load_schema("intake_answers.schema.json")) if e.startswith("definition")]

    def test_a_full_definition_validates_in_the_answers_and_in_the_profile(self):
        self.assertEqual(self.errors(DEFINITION), [])
        profile = build_profile(answers_with(DEFINITION))
        self.assertEqual(profile["definition"], DEFINITION)
        self.assertEqual(validate(profile, load_schema("project_profile.schema.json")), [])

    def test_the_section_is_strict(self):
        for name, bad in (("flow", dict(DEFINITION, flow="other")), ("connection", dict(DEFINITION, connection_type="mixed")),
                          ("unknown key", dict(DEFINITION, surprise=1)), ("scope", dict(DEFINITION, structural_intent={"scope": "everything"})),
                          ("supplier", dict(DEFINITION, structural_intent={"scope": "none", "inputs_by": ["the neighbour"]})),
                          ("no flow", {"connection_type": "grid_tied"})):
            with self.subTest(case=name):
                self.assertTrue(self.errors(bad), name)

    def test_a_minimal_definition_is_enough(self):
        self.assertEqual(self.errors({"flow": "definition"}), [])


class CoherenceTests(unittest.TestCase):
    def test_nothing_to_check_without_the_section(self):
        self.assertEqual(definition_errors(S.ANSWERS), [])

    def test_a_listed_field_holds_no_value(self):
        errors = definition_errors(answers_with({"flow": "definition", "unknown": ["supply.earthing_system"]}))
        self.assertEqual(len(errors), 1)
        self.assertIn("a value was given", errors[0])

    def test_the_identification_of_the_project_is_never_unknown_or_not_applicable(self):
        for path in ("project_code", "language", "client.name", "site.address"):
            for kind in ("unknown", "not_applicable"):
                with self.subTest(path=path, kind=kind):
                    self.assertTrue(any("identifies the project" in e for e in definition_errors(answers_with({"flow": "definition", kind: [path]}))))

    def test_a_field_is_not_unknown_and_not_applicable_at_once(self):
        errors = definition_errors(answers_with({"flow": "definition", "unknown": ["supply.source"], "not_applicable": ["supply.source"]}))
        self.assertTrue(any("unknown and as not applicable" in e for e in errors))

    def test_validate_answers_reports_the_coherence_after_the_schema(self):
        errors = validate_answers(answers_with({"flow": "definition", "unknown": ["client.name"]}))
        self.assertTrue(any("identifies the project" in e for e in errors))


class OldFlowUnchangedTests(unittest.TestCase):
    def test_answers_without_the_section_validate_and_build_the_same_profile(self):
        self.assertEqual(validate_answers(S.ANSWERS), [])
        self.assertNotIn("definition", build_profile(S.ANSWERS))

    def test_the_answers_file_of_the_old_flow_has_no_new_key(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertTrue(api.init_project(Path(tmp), "OLD-1", dict(S.ANSWERS, project_code="OLD-1"), clock=CLOCK, actor=ORC)["ok"])
            stored = json.loads((Path(tmp) / "OLD-1" / "inputs" / "intake_answers.json").read_text(encoding="utf-8"))
        self.assertNotIn("definition", stored)


class InitOpensTheDefinitionTests(unittest.TestCase):
    def init(self, root, code, answers):
        return api.init_project(root, code, dict(answers, project_code=code), clock=CLOCK, actor=ORC)

    def test_the_section_opens_the_definition_at_init(self):
        with tempfile.TemporaryDirectory() as tmp:
            answer = self.init(Path(tmp), "NEW-1", answers_with({"flow": "definition"}))
            self.assertEqual((answer["ok"], answer["data"]["workflow_state"]), (True, "definition"))
            status = api.status(Path(tmp) / "NEW-1", clock=CLOCK, actor=ORC)["data"]
            self.assertEqual(status["workflow"]["state"], "definition")
            self.assertEqual(status["workflow"]["allowed_transitions"], ["complete_definition"])

    def test_no_section_leaves_the_project_in_init(self):
        with tempfile.TemporaryDirectory() as tmp:
            answer = self.init(Path(tmp), "OLD-2", S.ANSWERS)
            self.assertEqual(answer["data"]["workflow_state"], "init")

    def test_an_incoherent_section_creates_nothing(self):
        with tempfile.TemporaryDirectory() as tmp:
            answer = self.init(Path(tmp), "BAD-1", answers_with({"flow": "definition", "unknown": ["client.name"]}))
            self.assertFalse(answer["ok"])
            self.assertEqual(answer["error"]["code"], "invalid_answers")
            self.assertFalse((Path(tmp) / "BAD-1").exists())


if __name__ == "__main__":
    unittest.main()
