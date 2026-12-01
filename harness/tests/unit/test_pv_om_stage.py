"""PV-23 in stage 3: `engine_inputs.pv.om` gives the O&M plan (research-derived, pending verification); the memorandum prints it with what was not found."""
import sys
import unittest
from pathlib import Path

import jsonschema

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_pv_stage as T  # noqa: E402
from disciplines.electrical_lv.pipeline import STAGES  # noqa: E402
from disciplines.electrical_lv.stages import rendering  # noqa: E402

import json  # noqa: E402

STATE = json.loads((Path(__file__).resolve().parents[2] / "schemas" / "master_project_state.schema.json").read_text(encoding="utf-8"))["properties"]["open_findings"]["items"]


def stage(om):
    section = {"document": T.PV.doc()}
    if om is not None:
        section["om"] = om
    return STAGES[2].run(T.ctx_with(section))


class OmStage(unittest.TestCase):
    def test_without_the_section_nothing_changes(self):
        res = stage(None)
        self.assertNotIn("om_plan", res.outputs["pv"])
        self.assertFalse([f for f in res.findings if f["field"].startswith("om/")])

    def test_an_empty_object_asks_for_the_research_plan_with_its_gaps(self):
        res = stage({})
        plan = res.outputs["pv"]["om_plan"]
        self.assertIn("visual_inspection", {t["id"] for t in plan["tasks"]})
        self.assertTrue(plan["not_found"])
        self.assertIn("epc_pv.om_plan", {c["function"] for c in res.engine_calls})

    def test_the_client_interval_and_exclusion_are_applied(self):
        plan = stage({"intervals_months": {"module_cleaning": 6}, "exclude": ["roof_maintenance"]}).outputs["pv"]["om_plan"]
        by = {t["id"]: t for t in plan["tasks"]}
        self.assertEqual((by["module_cleaning"]["every_months"], by["module_cleaning"]["source"]), (6, "client"))
        self.assertNotIn("roof_maintenance", by)

    def test_the_finding_is_a_note_in_both_languages_that_fits_the_state_schema(self):
        mine = [f for f in stage({}).findings if f["field"] == "om/plan"]
        self.assertEqual(len(mine), 1)
        self.assertEqual(mine[0]["severity"], "note")
        self.assertTrue(mine[0]["value"]["en"] and mine[0]["value"]["es"])
        jsonschema.validate(mine[0], STATE)

    def test_a_bad_section_blocks_the_stage_with_a_reason(self):
        for bad in ([], {"intervals": 1}, {"intervals_months": {"nope": 3}}, {"intervals_months": {"thermography": 0}}, {"exclude": "x"}):
            self.assertNotEqual(stage(bad).status, "ok", bad)

    def test_the_memorandum_prints_the_plan_and_what_was_not_found_only_when_asked(self):
        heads = lambda om: [b["text"] for b in rendering._pv_memo_report({"result": stage(om).outputs["pv"], "engine": {"name": "epc_pv", "version": "x"}}, "P")["blocks"] if b["type"] == "h"]  # noqa: E731
        self.assertIn("Operation and maintenance", heads({}))
        self.assertIn("Not found by the research", heads({}))
        self.assertNotIn("Operation and maintenance", heads(None))


if __name__ == "__main__":
    unittest.main()
