"""WND-05, WND-11, WND-12 in stage 3 and stage 11: `engine_inputs.pv.structure` and `.lightning` give the wind and the lightning memoranda (research-derived, pending verification) with their findings and documents."""
import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_pv_stage as T  # noqa: E402
import test_pipeline_wiring as W  # noqa: E402
from disciplines.electrical_lv.pipeline import STAGES, run  # noqa: E402
from disciplines.electrical_lv.stages import rendering  # noqa: E402

ENGINES = Path(__file__).resolve().parents[2] / "src" / "engines" / "calculation"
WIND = json.loads((ENGINES / "structures" / "examples" / "wind_table.json").read_text(encoding="utf-8"))
LIGHT = json.loads((ENGINES / "lightning" / "examples" / "lightning_structure.json").read_text(encoding="utf-8"))


def section(structure=True, lightning=True):
    document = T.PV.doc()
    template = dict(document["arrays"][0], inverter="auto", dc_ac_ratio=1.2, n_modules=1)
    for k in ("tilt_deg", "azimuth_deg"):
        template.pop(k, None)
    document["arrays"] = [template]
    sec = {"document": document, "layout": dict(copy.deepcopy(T.LAYOUT), fill=True, front_clearance_m=6.0)}
    if structure:
        wind = copy.deepcopy(WIND)
        for key in ("table", "project"):
            wind.pop(key)                                                # the table comes from the ground layout
        sec["structure"] = wind
    if lightning:
        light = copy.deepcopy(LIGHT)
        light.pop("project")
        light["structure"] = {"location": "isolated"}                    # the size comes from the site and the highest edge
        sec["lightning"] = light
    return sec


def stage(**kw):
    return STAGES[2].run(T.ctx_with(section(**kw)))


class Memoranda(unittest.TestCase):
    def test_both_memoranda_are_made_with_the_table_taken_from_the_layout(self):
        res = stage()
        self.assertEqual(res.status, "ok")
        pv = res.outputs["pv"]
        wind, light = pv["wind_memorandum"], pv["lightning_memorandum"]
        geometry = wind["results"]["geometry"]
        self.assertEqual(geometry["lowest_edge_height_m"], 6.0)
        self.assertEqual(geometry["depth_m"], pv["layout"]["table"]["slope_m"])
        self.assertAlmostEqual(geometry["length_m"], pv["layout"]["table"]["width_m"] * pv["layout"]["counts"]["tables"], places=2)
        self.assertEqual(light["inputs"]["structure"]["length_m"], pv["layout"]["site"]["width_m"])
        self.assertEqual(light["inputs"]["structure"]["height_m"], geometry["highest_edge_height_m"])
        self.assertEqual((wind["label"], light["label"]), ("Research-Derived, Pending Verification",) * 2)
        self.assertTrue({"epc_structures.wind_memorandum", "epc_lightning.lightning_memorandum"} <= {c["function"] for c in res.engine_calls})
        json.dumps(res.to_dict())

    def test_findings_are_in_both_languages_and_the_wind_note_is_replaced(self):
        findings = {f["field"]: f for f in stage().findings}
        for field in ("structure/wind_memorandum", "lightning/memorandum"):
            self.assertTrue(findings[field]["value"]["en"] and findings[field]["value"]["es"], field)
            self.assertEqual(findings[field]["severity"], "note")
        self.assertNotIn("structure/wind_pending", findings)                  # the memorandum replaces the generic note

    def test_a_failed_check_is_a_major_finding_and_makes_the_plant_not_feasible(self):
        sec = section(lightning=False)
        sec["structure"]["foundation"]["pile"]["length_m"] = 0.05             # a pile too short to take the tension
        res = STAGES[2].run(T.ctx_with(sec))
        major = [f for f in res.findings if f["field"] == "structure/wind_check"]
        self.assertEqual([f["severity"] for f in major], ["major"])
        self.assertIn("pile_pullout", major[0]["value"]["en"])
        self.assertFalse(res.outputs["pv"]["technical_feasibility"]["feasible"])

    def test_without_the_sections_nothing_changes_and_the_generic_note_stays(self):
        res = stage(structure=False, lightning=False)
        pv = res.outputs["pv"]
        self.assertNotIn("wind_memorandum", pv)
        self.assertIn("structure/wind_pending", {f["field"] for f in res.findings})

    def test_bad_sections_block_the_stage_with_a_reason(self):
        for sec_key, bad in (("structure", {}), ("structure", [1]), ("lightning", "x")):
            sec = section()
            sec[sec_key] = bad
            self.assertNotEqual(STAGES[2].run(T.ctx_with(sec)).status, "ok", (sec_key, bad))
        sec = section(lightning=False)
        del sec["structure"]["site"]
        res = STAGES[2].run(T.ctx_with(sec))
        self.assertNotEqual(res.status, "ok")
        sec = section(lightning=False)
        del sec["layout"]["front_clearance_m"]
        self.assertNotEqual(STAGES[2].run(T.ctx_with(sec)).status, "ok")          # no table and nothing to take it from


class Documents(unittest.TestCase):
    def test_stage_11_builds_the_two_documents_and_the_reports_have_their_sections(self):
        from types import SimpleNamespace as NS
        from disciplines.electrical_lv.stages import output_stages
        pv = stage().outputs["pv"]
        docs = output_stages.DocumentsStage.structure_documents(NS(results={3: NS(status="ok", outputs={"pv": pv})}))
        self.assertEqual(set(docs), {"wind_memorandum", "lightning_memorandum"})
        wind = rendering._wind_report(docs["wind_memorandum"], "P")
        heads = [b["text"] for b in wind["blocks"] if b["type"] == "h"]
        self.assertTrue({"1. Geometry", "2. Wind", "3. Forces on the table", "4. Stability", "Warnings", "Sources"} <= set(heads), heads)
        light = rendering._lightning_report(docs["lightning_memorandum"], "P")
        self.assertIn("1. Exposure", [b["text"] for b in light["blocks"] if b["type"] == "h"])
        self.assertEqual(output_stages.DocumentsStage.structure_documents(NS(results={})), {})

    def test_a_run_to_stage_11_renders_both_memoranda_as_files(self):
        inputs = W.inputs_doc()
        inputs["pv"] = section()
        inputs["documents"] = {"formats": ["pdf"]}
        with tempfile.TemporaryDirectory() as tmp:
            ctx = W.context(engine_inputs=inputs, work_dir=tmp)
            run(ctx, stop_after=11, run_id="r1")
            res = ctx.results[11]
            self.assertEqual(res.status, "ok", res.message)
            names = {d["name"] for d in res.outputs["documents"]}
            self.assertTrue({"wind_memorandum", "lightning_memorandum"} <= names, names)
            files = {p.name for p in Path(tmp).rglob("*.pdf")}
            self.assertTrue({"wind_memorandum.pdf", "lightning_memorandum.pdf"} <= files, files)


if __name__ == "__main__":
    unittest.main()
