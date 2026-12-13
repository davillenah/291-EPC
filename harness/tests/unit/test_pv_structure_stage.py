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

    def test_findings_are_in_both_languages(self):
        findings = {f["field"]: f for f in stage().findings}
        for field in ("structure/wind_memorandum", "lightning/memorandum"):
            self.assertTrue(findings[field]["value"]["en"] and findings[field]["value"]["es"], field)
            self.assertEqual(findings[field]["severity"], "note")

    def test_a_failed_check_is_a_major_finding(self):
        sec = section(lightning=False)
        sec["structure"]["foundation"]["pile"]["length_m"] = 0.05             # a pile too short to take the tension
        res = STAGES[2].run(T.ctx_with(sec))
        major = [f for f in res.findings if f["field"] == "structure/wind_check"]
        self.assertEqual([f["severity"] for f in major], ["major"])
        self.assertIn("pile_pullout", major[0]["value"]["en"])
        self.assertFalse(res.outputs["pv"]["technical_feasibility"]["feasible"])
        self.assertIn("structure/wind_check", res.outputs["pv"]["technical_feasibility"]["open_major_findings"])

    def test_without_the_sections_nothing_changes_and_only_the_wind_note_is_raised(self):
        res = stage(structure=False, lightning=False)
        pv = res.outputs["pv"]
        self.assertNotIn("wind_memorandum", pv)
        raised = [(f["field"], f["severity"]) for f in res.findings if f["field"].split("/")[0] in ("structure", "lightning")]
        self.assertEqual(raised, [("structure/wind_pending", "note")])                       # MIX-01 (SIM-24): a structure that is not calculated is said, never silent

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


class LoadsAndSensitivity(unittest.TestCase):
    def stage_with(self, **extra):
        sec = section()
        sec["structure"].update(extra)
        return STAGES[2].run(T.ctx_with(sec))

    def test_the_dead_load_is_the_modules_times_the_mass_per_metre_of_table(self):
        res = self.stage_with(module_mass_kg=38.3, racking_kg=500.0)
        doc = res.outputs["pv"]["wind_memorandum"]
        dead = doc["dead_load"]
        count = sum(int(t["modules"]) for t in res.outputs["pv"]["layout"]["tables"])
        self.assertEqual(dead["modules"], count)
        self.assertEqual(dead["total_module_mass_kg"], round(38.3 * count, 1))
        self.assertEqual(dead["per_metre_kg"], round(dead["total_module_mass_kg"] / doc["results"]["geometry"]["length_m"], 2))
        self.assertEqual((dead["racking_kg"], dead["mass_source"]), (500.0, "client"))
        self.assertIn("epc_structures.dead_load", {c["function"] for c in res.engine_calls})
        note = {f["field"]: f for f in res.findings}["structure/dead_load"]
        self.assertTrue(note["value"]["en"] and note["value"]["es"])

    def test_without_the_mass_the_dead_load_is_not_computed_and_a_note_says_so(self):
        res = self.stage_with()
        self.assertIsNone(res.outputs["pv"]["wind_memorandum"]["dead_load"])
        self.assertIn("not computed", {f["field"]: f for f in res.findings}["structure/dead_load"]["value"]["en"])

    def test_the_sensitivity_has_one_row_per_coefficient(self):
        res = self.stage_with(cp_sensitivity=[0.5, 1.0, 2.0])
        rows = res.outputs["pv"]["wind_memorandum"]["sensitivity"]["rows"]
        self.assertEqual([r["cp_net"] for r in rows], [0.5, 1.0, 2.0])
        self.assertAlmostEqual(rows[2]["normal_n"], 4 * rows[0]["normal_n"], delta=0.1)
        self.assertNotIn("sensitivity", self.stage_with().outputs["pv"]["wind_memorandum"])

    def test_the_report_prints_both_sections_only_when_there_is_something_to_print(self):
        from types import SimpleNamespace as NS
        from disciplines.electrical_lv.stages import output_stages
        docs = output_stages.DocumentsStage.structure_documents(NS(results={3: NS(status="ok", outputs={"pv": self.stage_with(module_mass_kg=38.3, cp_sensitivity=[1.0]).outputs["pv"]})}))
        heads = [b["text"] for b in rendering.to_report("wind_memorandum", docs["wind_memorandum"], "P", "en")["blocks"] if b["type"] == "h"]
        self.assertTrue({"[W-04] Dead load of the modules", "Sensitivity to the net pressure coefficient"} <= set(heads), heads)
        plain = output_stages.DocumentsStage.structure_documents(NS(results={3: NS(status="ok", outputs={"pv": self.stage_with(module_mass_kg=38.3).outputs["pv"]})}))
        self.assertNotIn("Sensitivity to the net pressure coefficient", [b["text"] for b in rendering.to_report("wind_memorandum", plain["wind_memorandum"], "P", "en")["blocks"] if b["type"] == "h"])


class Documents(unittest.TestCase):
    def test_stage_11_builds_the_two_documents_and_the_reports_have_their_sections(self):
        from types import SimpleNamespace as NS
        from disciplines.electrical_lv.stages import output_stages
        pv = stage().outputs["pv"]
        docs = output_stages.DocumentsStage.structure_documents(NS(results={3: NS(status="ok", outputs={"pv": pv})}))
        self.assertEqual(set(docs), {"wind_memorandum", "lightning_memorandum"})
        wind = rendering.to_report("wind_memorandum", docs["wind_memorandum"], "P", "en")
        heads = [b["text"] for b in wind["blocks"] if b["type"] == "h"]
        self.assertTrue({"1. Geometry of the table", "[W-01] Velocity pressure", "[W-02] Wind forces on the table", "[W-03] Stability of the structure", "Warnings", "Sources"} <= set(heads), heads)
        es = [b["text"] for b in rendering.to_report("wind_memorandum", docs["wind_memorandum"], "P", "es")["blocks"] if b["type"] == "h"]
        self.assertIn("[W-01] Presión de velocidad del viento", es)
        light = rendering.to_report("lightning_memorandum", docs["lightning_memorandum"], "P", "en")
        self.assertIn("[L-01] Lightning exposure of the structure", [b["text"] for b in light["blocks"] if b["type"] == "h"])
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
