"""ADR-0054, tranche 1, slice S5 (DFN-04): the connection type of the plant (grid-tied, off-grid, hybrid).

It is recorded, printed in the design basis and it gates the supply questions: an off-grid plant has no grid supply, so the earthing scheme and the short-circuit level it does not give are
Not applicable (no finding, nothing invented); a grid-tied or hybrid plant that does not give them must say Unknown. It changes no calculation: an off-grid plant that gives both values runs the
board calculation as any other.
"""
import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import synthetic_lv as S                                                            # noqa: E402
from test_definition_unknown import D24, FOLDER, NewFlowRun                        # noqa: E402

from disciplines.electrical_lv.intake.form import d24_marked, validate_answers   # noqa: E402
from disciplines.electrical_lv.intake.profile import build_profile               # noqa: E402


def answers(connection, drop=True):
    base = S.read_json(FOLDER / "intake_answers.json")
    if drop:
        base["supply"].pop("earthing_system")
        base["supply"].pop("short_circuit_level")
    base["definition"] = {"flow": "definition", "connection_type": connection}
    return base


class GateTests(unittest.TestCase):
    def test_off_grid_does_not_need_the_grid_supply_data(self):
        self.assertEqual(validate_answers(answers("off_grid")), [])
        profile = build_profile(answers("off_grid"))
        self.assertEqual(d24_marked(profile), ["earthing_system", "short_circuit_level"])
        self.assertIsNone(profile["supply"]["earthing_system"])

    def test_grid_tied_and_hybrid_still_need_them_or_an_explicit_unknown(self):
        for connection in ("grid_tied", "hybrid"):
            with self.subTest(connection=connection):
                errors = validate_answers(answers(connection))
                self.assertEqual(len(errors), 1)
                self.assertTrue(all("D24" in e and "short_circuit_level" in e for e in errors))

    def test_no_connection_type_means_no_gate(self):
        plain = answers("grid_tied")
        plain["definition"].pop("connection_type")
        self.assertEqual(len(validate_answers(plain)), 1)

    def test_an_off_grid_plant_that_gives_the_values_keeps_them(self):
        given = answers("off_grid", drop=False)
        self.assertEqual(validate_answers(given), [])
        self.assertEqual(d24_marked(build_profile(given)), [])

    def test_the_old_flow_is_not_affected(self):
        old = S.read_json(FOLDER / "intake_answers.json")
        self.assertEqual(validate_answers(old), [])
        old["supply"].pop("earthing_system")
        self.assertEqual(validate_answers(old), [])
        self.assertEqual(build_profile(old)["supply"]["earthing_system"], "TT")
        old["supply"].pop("short_circuit_level")
        self.assertTrue(any("D24" in e for e in validate_answers(old)))


class OffGridRunTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.run_ = NewFlowRun(drawing_date="2026-03-04", folder=FOLDER)
        cls.init = cls.run_.init(unknown=(), drop=D24, extra={"connection_type": "off_grid"})
        cls.run_.complete_definition()
        cls.code, cls.answer = cls.run_.run()

    @classmethod
    def tearDownClass(cls):
        cls.run_.cleanup()

    def test_the_off_grid_project_runs_to_the_end_with_no_d24_finding(self):
        self.assertEqual(self.code, 0, self.answer)
        findings = [f for p in self.run_.stage_files() for f in S.read_json(p).get("findings", [])]
        self.assertFalse([f for f in findings if f["severity"] in ("major", "blocking")])
        self.assertFalse([f for f in findings if f["field"].startswith("definition/unknown/")])
        statuses = {e["number"]: e["status"] for e in self.run_.ssot("../master_project_state.json")["stages"]}
        self.assertEqual({n: statuses[n] for n in (5, 6, 7, 8)}, {n: "not_available" for n in (5, 6, 7, 8)})

    def test_the_design_basis_prints_the_connection_type(self):
        documents = {d["name"] for d in self.run_.ssot("stage_11_documents.json")["outputs"]["documents"]}
        self.assertIn("design_basis", documents)
        self.assertEqual(self.run_.ssot("stage_01_intake.json")["outputs"]["profile"]["definition"]["connection_type"], "off_grid")

    def test_approval_needs_no_written_acceptance_because_nothing_is_unknown(self):
        S.envelope(self.run_.root, "submit", self.run_.code, *S.ORCHESTRATOR)
        approved = S.envelope(self.run_.root, "approve", self.run_.code, *S.ENGINEER)[1]
        self.assertTrue(approved["ok"], approved)


if __name__ == "__main__":
    unittest.main()
