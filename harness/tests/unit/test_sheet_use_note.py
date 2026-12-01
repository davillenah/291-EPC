"""SIM-13 (P4): an informational note when a plan fills little of its sheet. It reports, it never changes a drawing."""
import unittest

from disciplines.electrical_lv.stages import plan_drawings as P

SHEETS = {"A_plan_PB_sheet": {"format": "A1", "scale": 50, "use_pct": 30.2}, "A_lighting_PB_sheet": {"format": "A1", "scale": 25, "use_pct": 61.0},
          "B_sheet": {"format": "A1", "scale": 10, "use_pct": 40.0}, "C_sheet": {"format": "A1", "scale": 10, "use_pct": None}}


class LowUse(unittest.TestCase):
    def test_only_the_sheets_below_the_threshold_get_a_note(self):
        out = P.low_use_findings(SHEETS, "run-1", 7)
        self.assertEqual([f["document"] for f in out], ["A_plan_PB_sheet"])
        f = out[0]
        self.assertEqual((f["id"], f["severity"], f["verifier"], f["status"], f["run_id"]), ("F-0007", "note", "format-check", "open", "run-1"))
        self.assertIn("30.2 % of the free area on A1 at 1:50", f["value"])
        self.assertIn(" / ES: ", f["action"])
        self.assertNotIn("i18n", f)
        self.assertIn("not a norm", f["expected"])

    def test_the_threshold_is_forty_percent_and_exactly_forty_is_quiet(self):
        self.assertEqual(P.LOW_SHEET_USE_PCT, 40.0)
        self.assertEqual(P.low_use_findings({"x": {"format": "A1", "scale": 1, "use_pct": 39.9}}, "r", 1)[0]["document"], "x")
        self.assertEqual(P.low_use_findings({"x": {"format": "A1", "scale": 1, "use_pct": 40.0}}, "r", 1), [])

    def test_numbers_follow_each_other_and_an_empty_input_gives_nothing(self):
        two = {"a": {"format": "A1", "scale": 1, "use_pct": 1.0}, "b": {"format": "A1", "scale": 1, "use_pct": 2.0}}
        self.assertEqual([f["id"] for f in P.low_use_findings(two, "r", 3)], ["F-0003", "F-0004"])
        self.assertEqual(P.low_use_findings({}, "r", 1), [])


class FitsTheStateSchema(unittest.TestCase):
    """The master project state refuses unknown fields and unknown verifiers: the notes of SIM-13 and AUD-02 must fit it (they did not at first)."""

    def test_the_findings_pass_the_open_findings_schema(self):
        import json
        from pathlib import Path

        import jsonschema

        from disciplines.electrical_lv.stages import package_stage as K
        schema = json.loads((Path(__file__).resolve().parents[2] / "schemas" / "master_project_state.schema.json").read_text(encoding="utf-8"))
        item = schema["properties"]["open_findings"]["items"]
        notes = P.low_use_findings(SHEETS, "run-1", 1)
        import types
        res = types.SimpleNamespace(status="ok", outputs={"documents": [{"name": "d", "document": {"t": "Costo USD 20.000"}}]})
        notes += K.economic_findings(types.SimpleNamespace(results={K.DOCUMENTS: res}, pipeline_run_id="run-1"), 2)
        self.assertEqual(len(notes), 2)
        for note in notes:
            with self.subTest(document=note["document"]):
                jsonschema.validate(note, item)


if __name__ == "__main__":
    unittest.main()
