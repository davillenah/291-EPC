"""PVX-03: a plant with a roof and a ground field in one project. The ground arrays of `document` stay when the section has both `roof` and `layout`; the layout places only them and the roof places its own."""
import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_pv_stage as T  # noqa: E402
from disciplines.electrical_lv.pipeline import STAGES  # noqa: E402


def section(ground_id="G1", roof_id="R1"):
    document = T.PV.doc()
    template = {k: document["arrays"][0][k] for k in ("module", "inverter", "dc_ac_ratio")}
    document["arrays"] = [dict(document["arrays"][0], id=ground_id, n_modules=56)]
    roof = {"planes": [{"id": roof_id, "width_m": 12.0, "slope_m": 6.0, "setback_m": 0.5, "tilt_deg": 20, "azimuth_deg": 0}], "module_dimensions_mm": [2278, 1134], "module_gap_m": 0.02,
            "array": template, "target_modules": 10}
    return {"document": document, "roof": roof, "layout": copy.deepcopy(T.LAYOUT)}


class Mixed(unittest.TestCase):
    def test_both_parts_are_in_the_plant_with_their_own_placement(self):
        res = STAGES[2].run(T.ctx_with(section()))
        self.assertEqual(res.status, "ok")
        pv = res.outputs["pv"]
        self.assertEqual([a["id"] for a in pv["arrays"]], ["G1", "R1"])
        self.assertEqual(pv["counts"]["arrays"], 2)
        self.assertIn("layout", pv)
        self.assertIn("roof", pv)
        self.assertEqual(list(pv["layout"]["tilts_deg"]), ["G1"])                 # the layout placed only the ground array
        self.assertEqual({p["id"] for p in pv["roof"]["planes"]}, {"R1"})
        self.assertEqual(pv["counts"]["modules"], sum(a["modules"] for a in pv["arrays"]))

    def test_the_feasibility_needs_both_parts_to_fit(self):
        fits = lambda s: STAGES[2].run(T.ctx_with(s)).outputs["pv"]["technical_feasibility"]["checks"]["structure_holds_the_modules"]  # noqa: E731
        self.assertTrue(fits(section()))
        small = section()
        small["roof"]["target_modules"] = 500
        self.assertFalse(fits(small))

    def test_the_same_array_id_on_the_roof_and_on_the_ground_is_refused_in_both_languages(self):
        res = STAGES[2].run(T.ctx_with(section(ground_id="R1")))
        self.assertNotEqual(res.status, "ok")
        self.assertTrue(" / " in " ".join(str(m) for m in (res.message, res.findings)))

    def test_a_roof_without_a_layout_still_replaces_the_document_arrays(self):
        s = section()
        del s["layout"]
        pv = STAGES[2].run(T.ctx_with(s)).outputs["pv"]
        self.assertEqual([a["id"] for a in pv["arrays"]], ["R1"])


class MixedDrawings(unittest.TestCase):
    def test_a_mixed_run_reaches_stage_10_and_draws_the_ground_sheets_and_the_roof_sheets(self):
        import tempfile
        import test_pipeline_wiring as W
        from disciplines.electrical_lv.pipeline import run
        inputs = W.inputs_doc()
        inputs["pv"] = section()
        with tempfile.TemporaryDirectory() as tmp:
            ctx = W.context(engine_inputs=inputs, work_dir=tmp)
            run(ctx, stop_after=10, run_id="r1")
            res = ctx.results[10]
        self.assertEqual(res.status, "ok")
        kinds = {k.rsplit("_pv_", 1)[1] for k in res.outputs["pv_sheets"]}
        self.assertTrue({"layout_sheet", "roof_layout_sheet"} <= kinds, kinds)


if __name__ == "__main__":
    unittest.main()
