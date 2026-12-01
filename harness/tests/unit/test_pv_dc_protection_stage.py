"""PV-16 in stage 3: `engine_inputs.pv.dc_protection` gives the string fuse window of each array, with notes on what the harness does not size."""
import copy
import json
import sys
import unittest
from pathlib import Path

import jsonschema

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_pv_stage as T  # noqa: E402
from disciplines.electrical_lv.pipeline import STAGES  # noqa: E402

STATE = json.loads((Path(__file__).resolve().parents[2] / "schemas" / "master_project_state.schema.json").read_text(encoding="utf-8"))["properties"]["open_findings"]["items"]


def stage(protection):
    section = {"document": T.PV.doc()}
    if protection is not None:
        section["dc_protection"] = protection
    return STAGES[2].run(T.ctx_with(section))


class DcProtection(unittest.TestCase):
    def test_without_the_section_nothing_changes(self):
        res = stage(None)
        self.assertNotIn("dc_protection", res.outputs["pv"])
        self.assertFalse([f for f in res.findings if f["field"].startswith("dc_fuse") or f["field"].startswith("dc_protection")])

    def test_an_empty_object_asks_for_the_window_alone(self):
        res = stage({})
        rows = res.outputs["pv"]["dc_protection"]
        self.assertEqual([r["array"] for r in rows], [a["id"] for a in res.outputs["pv"]["arrays"]])
        for r in rows:
            self.assertIsNone(r["selected_a"])
            self.assertLess(r["lower_a"], r["upper_a"])
            self.assertEqual(r["label"], "Research-Derived, Pending Verification")
        self.assertIn("epc_pv.string_fuse", {c["function"] for c in res.engine_calls})

    def test_the_findings_are_notes_in_both_languages_that_fit_the_state_schema(self):
        res = stage({"module_max_series_fuse_a": 25, "fuse_ratings_a": [10, 12, 15, 16, 20, 25, 30]})
        mine = [f for f in res.findings if f["field"].startswith("dc_fuse") or f["field"] == "dc_protection/notes"]
        self.assertEqual(len(mine), len(res.outputs["pv"]["arrays"]) + 1)
        for f in mine:
            with self.subTest(field=f["field"]):
                self.assertEqual(f["severity"], "note")
                self.assertTrue(f["value"]["en"] and f["value"]["es"])
                jsonschema.validate(f, STATE)
        notes = [f for f in mine if f["field"] == "dc_protection/notes"][0]
        self.assertIn("rapid shutdown", notes["value"]["en"].lower())

    def test_a_module_limit_under_the_lower_bound_is_a_major_conflict_finding(self):
        res = stage({"module_max_series_fuse_a": 1})
        majors = [f for f in res.findings if f["field"].endswith("/conflict")]
        self.assertTrue(majors)
        for f in majors:
            self.assertEqual(f["severity"], "major")
            jsonschema.validate(f, STATE)

    def test_a_bad_input_blocks_the_stage(self):
        for bad in ({"lenght": 1}, {"module_max_series_fuse_a": -3}, {"fuse_ratings_a": []}, {"fuse_ratings_a": [10, "x"]}, []):
            with self.subTest(bad=bad):
                self.assertEqual(stage(copy.deepcopy(bad)).status, "blocked")


if __name__ == "__main__":
    unittest.main()
