"""ADR-0054, tranche 1, slice S8: the ten acceptance points of the repeat of Project 02 (docs/PROJECT_CREATION_WORKFLOW.md, section 6) that a test can check, on fictional data only.

Each test is named after its point. The repeat itself (sim-019) checks the same points through the official page, from a clean checkout of the release candidate; this file checks them on every
change. Point 9 (the Project 01 benchmark) is checked here on the fictional reference PV plant of the old flow with the numbers captured on `dev` before tranche 1 started (S0); the Project 01
numbers themselves are checked in the simulation, with live PVGIS.
"""
import re
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import synthetic_lv as S                                   # noqa: E402
from test_definition_unknown import D24, FOLDER, STILL_UNKNOWN, NewFlowRun    # noqa: E402

LANDING = S.REPO / "harness" / "tools" / "landing"
sys.path.insert(0, str(LANDING))
import server  # noqa: E402

REFERENCE_OLD_FLOW = {"ac_kwh": 182.688, "yield": 11.863, "dc_kwp": 15.4, "ac_kw": 10.0, "modules": 28, "feasible": True}      # reference_pv_plant on dev d762c1e, before tranche 1


def docx_text(path):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", zipfile.ZipFile(path).read("word/document.xml").decode("utf8", "ignore")))


class NewFlow(unittest.TestCase):
    """One project of the new flow: D24 unknown, grid-tied, structural intent `analysis only`."""

    @classmethod
    def setUpClass(cls):
        cls.run_ = NewFlowRun(drawing_date="2026-03-04", folder=FOLDER)
        cls.init = cls.run_.init(extra={"connection_type": "grid_tied", "structural_intent": {"scope": "analysis_only"}})
        cls.refused = S.envelope(cls.run_.root, "run", cls.run_.code, "--loads", str(FOLDER / "loads.json"), "--engine-inputs", str(cls.run_.engine_inputs_file), "--mode", "edit", *S.ORCHESTRATOR)
        cls.completed = cls.run_.complete_definition()
        cls.code, cls.answer = cls.run_.run()
        cls.docs = cls.run_.project / "deliverables" / "TR-001" / "06_DOCUMENTS"

    @classmethod
    def tearDownClass(cls):
        cls.run_.cleanup()

    def findings(self):
        return [f for p in self.run_.stage_files() for f in S.read_json(p).get("findings", [])]

    def test_point_01_the_project_stops_in_definition_and_says_so(self):
        self.assertEqual(self.init[1]["data"]["workflow_state"], "definition")
        self.assertFalse(self.refused[1]["ok"])
        self.assertEqual(self.refused[1]["error"]["code"], "in_definition")
        self.assertIn("being defined", self.refused[1]["error"]["message"])

    def test_point_02_earthing_and_short_circuit_are_marked_unknown_and_no_value_is_typed(self):
        profile = self.run_.ssot("stage_01_intake.json")["outputs"]["profile"]
        self.assertEqual(profile["definition"]["unknown"], STILL_UNKNOWN)
        self.assertEqual(profile["supply"]["earthing_system"], "TT")
        self.assertIsNone(profile["supply"]["short_circuit_level"])

    def test_point_06_the_unknowns_reach_the_findings_and_the_documents(self):
        self.assertEqual(self.code, 0, self.answer)
        mine = sorted(f["field"] for f in self.findings() if f["field"].startswith("definition/unknown/"))
        self.assertEqual(mine, [f"definition/unknown/{p}" for p in sorted(STILL_UNKNOWN)])
        text = docx_text(next(self.docs.glob("*design_basis.docx")))
        self.assertIn("Data marked Unknown (to be obtained): supply.short_circuit_level", text)
        self.assertIn("not given by the client", text)

    def test_point_07_the_documents_state_the_analysis_and_the_approval_separately(self):
        for path in self.docs.glob("*.docx"):
            text = docx_text(path)
            self.assertIn("Structural analysis: ", text, path.name)
            self.assertIn("Structural approval: NOT EVALUATED", text, path.name)

    def test_point_08_approval_refuses_while_a_d24_item_is_unknown_unless_the_reason_is_written(self):
        root, code = self.run_.root, self.run_.code
        S.envelope(root, "submit", code, *S.ORCHESTRATOR)
        refused = S.envelope(root, "approve", code, *S.ENGINEER)[1]
        self.assertFalse(refused["ok"])
        self.assertIn("major finding", refused["error"]["message"])
        self.assertTrue(S.envelope(root, "approve", code, "--accept-major", "the distributor will give the supply data", *S.ENGINEER)[1]["ok"])

    def test_point_10_the_pv_study_is_approved_while_the_structural_approval_stays_not_evaluated(self):
        cover = self.run_.project / "deliverables" / "TR-001" / "TR-001_transmittal.pdf"
        from pypdf import PdfReader
        text = " ".join(page.extract_text() or "" for page in PdfReader(str(cover)).pages)
        self.assertIn("PV study: APPROVED", text)
        self.assertIn("Structural approval: NOT EVALUATED", text)
        manifest = S.read_json(self.run_.manifests()[0])
        self.assertEqual(manifest["review_status"], "approved")
        self.assertFalse(manifest["structural"]["approval_pending"])


class TheForm(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def answers(self, **extra):
        base = {"client.name": "Invented client (fictional)", "site.address": "Invented place", "site.installation_type": "PV plant on a roof", "supply.voltage.value": "380",
                "supply.voltage.unit": "V", "language": "es", "pv.mode": "rooftop", "pv.latitude_deg": "-34.61", "pv.longitude_deg": "-58.95", "pv.roof_width_m": "48", "pv.roof_slope_m": "30",
                "definition.flow": "definition", "supply.earthing_system": "", "supply.short_circuit_level.value": ""}
        return {"discipline": ["electrical", "pv"], "folder": str(self.root / "ACC-1"), "answers": dict(base, **extra)}

    def test_points_03_04_05_the_form_asks_the_connection_and_the_structural_intent_and_lists_everything_once(self):
        report = server.handle(self.root, self.answers(**{"pv.roof_width_m": ""}), False)
        asked = {p["detail"] for p in report["definition"]["problems"] if p["code"] == "definition_missing"}
        self.assertEqual(asked, {"definition.connection_type", "definition.structural_intent.scope"})
        codes = {p["code"] for p in report["definition"]["problems"]}
        self.assertTrue({"pv_missing", "definition_missing", "form"} <= codes)           # the plant, the definition and the electrical data, in one answer
        for problem in report["definition"]["problems"]:
            self.assertTrue(problem["text"]["en"] and problem["text"]["es"])

    def test_point_02_the_form_takes_unknown_for_the_supply_data_and_the_two_questions(self):
        unknown = "supply.earthing_system, supply.short_circuit_level, definition.connection_type, definition.structural_intent.scope"
        report = server.handle(self.root, self.answers(**{"definition.unknown": unknown}), False)
        self.assertEqual(report["definition"]["problems"], [])
        self.assertEqual(report["results"]["electrical"]["state"], "valid")


class OldFlow(unittest.TestCase):
    def test_point_09_the_old_flow_gives_what_it_gave_before_tranche_1(self):
        run = S.SyntheticRun(drawing_date="2026-03-04", folder=FOLDER)
        self.addCleanup(run.cleanup)
        run.init()
        code, answer = run.run()
        self.assertEqual(code, 0, answer)
        pv_out = run.ssot("stage_03_loads_demand.json")["outputs"]["pv"]
        got = {"ac_kwh": pv_out["totals"]["ac_kwh"], "yield": pv_out["totals"]["specific_yield_kwh_kwp"], "dc_kwp": pv_out["totals"]["dc_kwp"], "ac_kw": pv_out["totals"]["ac_kw"],
               "modules": pv_out["counts"]["modules"], "feasible": pv_out["technical_feasibility"]["feasible"]}
        self.assertEqual(got, REFERENCE_OLD_FLOW)
        self.assertEqual({e["status"] for e in run.ssot("../master_project_state.json")["stages"]}, {"ok"})
        self.assertNotIn("definition", run.ssot("stage_01_intake.json")["outputs"]["profile"])


if __name__ == "__main__":
    unittest.main()
