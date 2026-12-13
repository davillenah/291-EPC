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


class WindNote(unittest.TestCase):
    """SIM-24: a ground or flat-roof structure raises the wind note (a roof plant has `roof_wind_pending`); a high structure says so."""

    def fields(self, sec):
        return {f["field"]: f for f in STAGES[2].run(T.ctx_with(sec)).findings}

    def test_a_ground_layout_gets_the_note_in_both_languages_and_a_high_one_says_it_is_exposed(self):
        low = {"document": T.PV.doc(), "layout": copy.deepcopy(T.LAYOUT)}
        note = self.fields(low)["structure/wind_pending"]
        self.assertEqual(note["severity"], "note")
        self.assertTrue(note["value"]["en"] and note["value"]["es"])
        self.assertNotIn("above the ground", note["value"]["en"])
        high = {"document": T.PV.doc(), "layout": dict(copy.deepcopy(T.LAYOUT), front_clearance_m=6.0)}
        self.assertIn("6 m above the ground", self.fields(high)["structure/wind_pending"]["value"]["en"])
        self.assertIn("6 m del suelo", self.fields(high)["structure/wind_pending"]["value"]["es"])

    def test_a_roof_only_plant_has_no_such_note_and_a_mixed_one_has_it_once(self):
        roof_only = section()
        del roof_only["layout"]
        self.assertNotIn("structure/wind_pending", self.fields(roof_only))
        findings = [f for f in STAGES[2].run(T.ctx_with(section())).findings if f["field"] == "structure/wind_pending"]
        self.assertEqual(len(findings), 1)


class TransformerAgainstGeneration(unittest.TestCase):
    """SIM-27: a transformer below the AC power of the plant raises a major finding; a larger one does not."""

    def run_stage_4(self, demand_kva):
        import test_pipeline_wiring as W
        from disciplines.electrical_lv.pipeline import run
        inputs = W.inputs_doc()
        inputs["pv"] = section()
        inputs["transformer"] = {"demand_kva": demand_kva, "reserve_pct": 0, "secondary_v": 400}
        ctx = W.context(engine_inputs=inputs)
        run(ctx, stop_after=3, run_id="r6")
        return STAGES[3].run(ctx), ctx.results[3].outputs["pv"]["totals"]["ac_kw"]

    def test_a_transformer_below_the_plant_ac_power_is_a_major_finding_in_both_languages(self):
        res, ac_kw = self.run_stage_4(1)
        self.assertLess(res.outputs["rating_kva"], ac_kw)
        found = [f for f in res.findings if f["field"] == "transformer/pv_generation"]
        self.assertEqual([f["severity"] for f in found], ["major"])
        self.assertTrue(found[0]["value"]["en"] and found[0]["value"]["es"])

    def test_a_transformer_that_carries_the_generation_has_no_such_finding(self):
        res, ac_kw = self.run_stage_4(400)
        self.assertGreaterEqual(res.outputs["rating_kva"], ac_kw)
        self.assertFalse([f for f in res.findings if f["field"] == "transformer/pv_generation"])


if __name__ == "__main__":
    unittest.main()
