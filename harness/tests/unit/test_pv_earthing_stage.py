"""PV-17 in stage 3: `engine_inputs.pv.earthing` gives the minimum frame bonding conductor, with notes on what the harness does not decide."""
import json
import sys
import unittest
from pathlib import Path

import jsonschema

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_pv_stage as T  # noqa: E402
from disciplines.electrical_lv.pipeline import STAGES  # noqa: E402

STATE = json.loads((Path(__file__).resolve().parents[2] / "schemas" / "master_project_state.schema.json").read_text(encoding="utf-8"))["properties"]["open_findings"]["items"]


def stage(earthing):
    section = {"document": T.PV.doc()}
    if earthing is not None:
        section["earthing"] = earthing
    return STAGES[2].run(T.ctx_with(section))


class Earthing(unittest.TestCase):
    def test_without_the_section_nothing_changes(self):
        res = stage(None)
        self.assertNotIn("earthing", res.outputs["pv"])
        self.assertFalse([f for f in res.findings if f["field"].startswith("earthing")])

    def test_an_empty_object_asks_for_the_copper_minimum(self):
        res = stage({})
        self.assertEqual(res.outputs["pv"]["earthing"]["min_mm2"], 6.0)
        self.assertIn("epc_pv.bonding_conductor", {c["function"] for c in res.engine_calls})

    def test_lightning_protection_and_material_change_the_section(self):
        self.assertEqual(stage({"material": "aluminium", "lightning_protection": True}).outputs["pv"]["earthing"]["min_mm2"], 25.0)

    def test_the_findings_are_notes_in_both_languages_that_fit_the_state_schema(self):
        res = stage({"material": "steel", "lightning_protection": True})
        mine = [f for f in res.findings if f["field"].startswith("earthing/")]
        self.assertEqual(len(mine), 2)
        for f in mine:
            with self.subTest(field=f["field"]):
                self.assertEqual(f["severity"], "note")
                self.assertTrue(f["value"]["en"] and f["value"]["es"])
                jsonschema.validate(f, STATE)
        self.assertIn("not sized", mine[0]["value"]["en"])

    def test_a_bad_input_blocks_the_stage(self):
        for bad in ({"metal": 1}, {"material": "wood"}, {"lightning_protection": "yes"}, []):
            with self.subTest(bad=bad):
                self.assertEqual(stage(bad).status, "blocked")


if __name__ == "__main__":
    unittest.main()
