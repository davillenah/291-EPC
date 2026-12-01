"""PV-15 in stage 3: `engine_inputs.pv.dc_cables` gives the DC string cable of each array, as research-derived values pending verification."""
import copy
import json
import sys
import unittest
from pathlib import Path

import jsonschema

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_pv_stage as T  # noqa: E402
from disciplines.electrical_lv.pipeline import STAGES  # noqa: E402

GIVEN = {"length_m": 60, "ambient_c": 45, "installation": "single_on_surface"}
STATE = json.loads((Path(__file__).resolve().parents[2] / "schemas" / "master_project_state.schema.json").read_text(encoding="utf-8"))["properties"]["open_findings"]["items"]


def stage(dc):
    section = {"document": T.PV.doc()}
    if dc is not None:
        section["dc_cables"] = dc
    return STAGES[2].run(T.ctx_with(section))


class DcCables(unittest.TestCase):
    def test_without_the_section_nothing_changes(self):
        res = stage(None)
        self.assertNotIn("dc_cables", res.outputs["pv"])
        self.assertFalse([f for f in res.findings if f["field"].startswith("dc_cable")])

    def test_each_array_gets_a_cable_with_its_label_and_a_note_that_fits_the_state_schema(self):
        res = stage(copy.deepcopy(GIVEN))
        self.assertEqual(res.status, "ok", res.message)
        rows = res.outputs["pv"]["dc_cables"]
        self.assertEqual([r["array"] for r in rows], [a["id"] for a in res.outputs["pv"]["arrays"]])
        for r in rows:
            self.assertTrue(r["ok"], r)
            self.assertIn(r["section_mm2"], (4, 6, 10))
            self.assertEqual(r["label"], "Research-Derived, Pending Verification")
            self.assertLessEqual(r["drop_pct"], r["limit_pct"])
            self.assertGreaterEqual(r["ampacity_a"], r["design_current_a"])
        notes = [f for f in res.findings if f["field"].startswith("dc_cable/")]
        self.assertEqual(len(notes), len(rows))
        for f in notes:
            self.assertEqual(f["severity"], "note")
            self.assertTrue(f["value"]["en"] and f["value"]["es"])
            jsonschema.validate(f, STATE)
        self.assertEqual({"epc_pv.size_string_cable", "epc_feeder_sizing.resistencia_ohm_km"} - {c["function"] for c in res.engine_calls}, set())

    def test_a_string_no_section_serves_is_a_major_finding_in_both_languages(self):
        res = stage(dict(GIVEN, length_m=5000))
        majors = [f for f in res.findings if f["field"].endswith("/sized")]
        self.assertTrue(majors)
        for f in majors:
            self.assertEqual(f["severity"], "major")
            self.assertTrue(f["value"]["en"] and f["value"]["es"] and " / " in f["action"])
            jsonschema.validate(f, STATE)
        self.assertFalse(res.outputs["pv"]["dc_cables"][0]["ok"])

    def test_a_missing_or_unknown_input_blocks_the_stage_and_nothing_is_defaulted(self):
        for bad in ({"length_m": 60, "ambient_c": 45}, dict(GIVEN, lenght_m=1), dict(GIVEN, installation="buried"), dict(GIVEN, ambient_c=120)):
            with self.subTest(bad=bad):
                res = stage(bad)
                self.assertEqual(res.status, "blocked", res.message)

    def test_the_numbers_come_from_the_engine_and_the_ac_engine(self):
        import epc_pv
        from epc_feeder_sizing.api import resistencia_ohm_km
        res = stage(copy.deepcopy(GIVEN))
        row = res.outputs["pv"]["dc_cables"][0]
        array = res.outputs["pv"]["arrays"][0]
        module = T.PV.doc()["arrays"][0]["module"]
        temp = epc_pv.dc_cable_conductor_temp_c()
        direct = epc_pv.size_string_cable({"isc_a": module["isc_a"], "imp_a": module["imp_a"], "vmp_v": module["vmp_v"], "n_series": array["strings"]["n_series"]}, length_m=60, ambient_c=45,
                                          installation="single_on_surface", resistance_ohm_km={s: resistencia_ohm_km(s, "cu", temp) for s in epc_pv.dc_cable_sections("single_on_surface")})
        self.assertEqual({k: row[k] for k in direct}, direct)


if __name__ == "__main__":
    unittest.main()
