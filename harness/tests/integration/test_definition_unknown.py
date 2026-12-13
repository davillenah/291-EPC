"""ADR-0054, tranche 1, slice S4 (DFN-03): a project of the new flow whose D24 supply data are Unknown.

The photovoltaic reference project (fictional) is created with the earthing scheme and the short-circuit level marked Unknown and left out of the answers. The run must go to the
end without inventing either value: the board calculation and what needs it are `not_available`, the plant and the design basis are made, each unknown is a finding, and the
engineer of record cannot approve while the D24 findings are open unless the reason is written (OD-17: `major`). The old flow is covered by `test_reference_projects.py`.
"""
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import synthetic_lv as S   # noqa: E402

from disciplines.electrical_lv.store import ProjectStore   # noqa: E402

FOLDER = S.REPO / "harness" / "tests" / "golden_projects" / "reference_pv_plant"
D24 = ["supply.earthing_system", "supply.short_circuit_level"]
STILL_UNKNOWN = ["supply.short_circuit_level"]      # an earthing scheme the person does not give is TT by default (owner decision 2026-12-13)
REQUESTER = ("--actor-role", "requester", "--actor-id", "req-1")


class NewFlowRun(S.SyntheticRun):
    """The reference PV project created with the `definition` section: D24 unknown, and the definition completed by the requester before the run (edit mode, to be mode-independent)."""

    def init(self, unknown=tuple(D24), extra=None, drop=None):
        answers = S.read_json(self.folder / "intake_answers.json")
        for path in (unknown if drop is None else drop):
            node = answers
            *parents, leaf = path.split(".")
            for part in parents:
                node = node[part]
            node.pop(leaf, None)
        answers["definition"] = dict({"flow": "definition", "unknown": list(unknown), "structural_intent": {"scope": "analysis_only"}}, **(extra or {}))
        answers_file = self.work / "answers.json"
        answers_file.write_text(json.dumps(answers), encoding="utf-8")
        self.init_result = S.envelope(self.root, "init", self.code, "--answers", str(answers_file), *S.ORCHESTRATOR)
        store = ProjectStore(self.project)
        store.write_input("loads/loads.json", (self.folder / "loads.json").read_bytes())
        store.write_input("engine_inputs.json", self.frozen_engine_inputs())
        return self.init_result

    def complete_definition(self):
        return S.envelope(self.root, "definition", "complete", self.code, *REQUESTER)

    def run(self, run_id=None, revision="R0"):
        self.run_result = S.envelope(self.root, "run", self.code, "--loads", str(self.folder / "loads.json"), "--engine-inputs", str(self.engine_inputs_file), "--mode", "edit",
                                     "--run-id", run_id or self.run_id, "--revision", revision, "--detail", *S.ORCHESTRATOR)
        return self.run_result


class UnknownD24Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.run_ = NewFlowRun(drawing_date="2026-03-04", folder=FOLDER)
        cls.init = cls.run_.init()
        cls.completed = cls.run_.complete_definition()
        cls.code, cls.answer = cls.run_.run()

    @classmethod
    def tearDownClass(cls):
        cls.run_.cleanup()

    def statuses(self):
        return {e["number"]: e["status"] for e in self.run_.ssot("../master_project_state.json")["stages"]}

    def findings(self):
        out = []
        for path in self.run_.stage_files():
            out += S.read_json(path).get("findings", [])
        return out

    def test_the_project_opens_in_definition_and_the_requester_completes_it(self):
        self.assertEqual(self.init[1]["data"]["workflow_state"], "definition")
        self.assertEqual(self.completed[1]["data"]["workflow_state"], "intake_done")

    def test_the_run_reaches_the_end_without_a_value_for_the_unknown_data(self):
        self.assertEqual(self.code, 0, self.answer)
        got = self.statuses()
        self.assertEqual({n: got[n] for n in (1, 2, 3, 4, 9, 11, 12)}, {n: "ok" for n in (1, 2, 3, 4, 9, 11, 12)})
        self.assertEqual({n: got[n] for n in (5, 6, 7, 8, 10)}, {n: "not_available" for n in (5, 6, 7, 8, 10)})
        profile = self.run_.ssot("stage_01_intake.json")["outputs"]["profile"]
        self.assertEqual(profile["supply"]["earthing_system"], "TT")
        self.assertIn("not given by the client", profile["supply"]["earthing_origin"])
        self.assertIsNone(profile["supply"]["short_circuit_level"])

    def test_the_plant_is_still_calculated(self):
        pv = self.run_.ssot("stage_03_loads_demand.json")["outputs"]["pv"]
        self.assertGreater(pv["totals"]["ac_kwh"], 0)
        self.assertNotIn("load_schedule", self.run_.ssot("stage_03_loads_demand.json")["outputs"])

    def test_each_unknown_is_a_finding_and_the_d24_ones_are_major(self):
        mine = [f for f in self.findings() if f["field"].startswith("definition/unknown/")]
        self.assertEqual(sorted((f["field"], f["severity"]) for f in mine), [(f"definition/unknown/{p}", "major") for p in sorted(STILL_UNKNOWN)])
        for finding in mine:
            self.assertIn(" / ", finding["action"])               # English and Spanish
        self.assertFalse([f for f in self.findings() if f["severity"] == "blocking"])

    def test_the_design_basis_lists_the_unknowns(self):
        documents = {d["name"]: d for d in self.run_.ssot("stage_11_documents.json")["outputs"]["documents"]}
        self.assertIn("design_basis", documents)
        self.assertNotIn("calculation_memo", documents)           # the board memorandum needs the board calculation
        pending = {p["name"]: p for p in self.run_.ssot("stage_11_documents.json")["outputs"]["pending_documents"]}
        self.assertTrue(pending and all("D24" in p["reason"] for p in pending.values()))

    def test_approval_is_refused_while_the_d24_findings_are_open_unless_the_engineer_writes_the_reason(self):
        root, code = self.run_.root, self.run_.code
        S.envelope(root, "submit", code, *S.ORCHESTRATOR)
        refused = S.envelope(root, "approve", code, *S.ENGINEER)[1]
        self.assertFalse(refused["ok"])
        self.assertIn("major finding", refused["error"]["message"])
        accepted = S.envelope(root, "approve", code, "--accept-major", "the supply data come from the distributor, requested", *S.ENGINEER)[1]
        self.assertTrue(accepted["ok"], accepted)
        self.assertEqual(accepted["data"]["workflow_state"], "approved")


class OtherUnknownsTests(unittest.TestCase):
    def test_an_unknown_that_is_not_d24_is_a_note_and_the_run_does_not_need_it(self):
        run = NewFlowRun(drawing_date="2026-03-04", folder=FOLDER)
        self.addCleanup(run.cleanup)
        run.init(unknown=("supply.source",))                      # absent from the answers, listed Unknown: only a note
        self.assertEqual(run.complete_definition()[1]["data"]["workflow_state"], "intake_done")
        code, answer = run.run()
        self.assertEqual(code, 0, answer)
        self.assertEqual({e["status"] for e in run.ssot("../master_project_state.json")["stages"]}, {"ok"})
        findings = [f for p in run.stage_files() for f in S.read_json(p).get("findings", []) if f["field"].startswith("definition/unknown/")]
        self.assertEqual([(f["field"], f["severity"]) for f in findings], [("definition/unknown/supply.source", "note")])


if __name__ == "__main__":
    unittest.main()
