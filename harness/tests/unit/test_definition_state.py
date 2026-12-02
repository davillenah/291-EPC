"""ADR-0054, tranche 1, slice S2 (DFN-01, DFN-06): the `definition` state, its three transitions and the role that completes it.

Two levels: the state machine (who may trigger what, which state each one needs) and the API (a run is refused while the project is being
defined; the old flow `init -> intake_done` is untouched). Nothing here changes a calculation.
"""
import tempfile
import unittest
from pathlib import Path

import test_pipeline_wiring as W
import test_ssot_wired_pipeline as S

from epc_platform import api
from epc_platform.events import EventLog
from epc_platform.permissions import PermissionDenied
from epc_platform.workflow import STATES, TRANSITIONS, Workflow, WorkflowError

CLOCK = lambda: "2026-01-01T00:00:00Z"  # noqa: E731
ORC = {"role": "orchestrator", "id": "o1"}
ENG = {"role": "engineer_of_record", "id": "e1"}
REQ = {"role": "requester", "id": "r1"}
CODE = "DEF-1"


class StateMachineTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.project = Path(tmp.name) / "P1"
        self.project.mkdir()
        self.wf = Workflow(self.project, EventLog.for_project(self.project, CLOCK))

    def test_definition_sits_between_init_and_intake_done_and_is_a_destination(self):
        self.assertEqual(STATES[:3], ("init", "definition", "intake_done"))
        self.assertEqual(TRANSITIONS["open_definition"], ("init", "definition"))
        self.assertEqual(TRANSITIONS["complete_definition"], ("definition", "intake_done"))
        self.assertEqual(TRANSITIONS["reopen_definition"], ("intake_done", "definition"))

    def test_the_new_path_reaches_intake_done_and_the_requester_is_recorded(self):
        self.wf.transition("open_definition", "orchestrator", "o1", "r1")
        self.assertEqual(self.wf.state, "definition")
        self.assertEqual(self.wf.allowed_transitions(), ["complete_definition"])
        self.wf.transition("complete_definition", "requester", "r1", "r1")
        self.assertEqual(self.wf.state, "intake_done")
        last = self.wf.history()[-1]
        self.assertEqual((last["role"], last["actor_id"], last["transition"]), ("requester", "r1", "complete_definition"))

    def test_only_the_requester_completes_the_definition(self):
        self.wf.transition("open_definition", "engineer_of_record", "e1", "r1")
        for role in ("orchestrator", "engineer_of_record", "reviewing_engineer", "calc_check"):
            with self.subTest(role=role):
                with self.assertRaises(PermissionDenied):
                    self.wf.transition("complete_definition", role, "x", "r1")
        self.assertEqual(self.wf.state, "definition")

    def test_the_requester_cannot_open_reopen_or_run(self):
        for name in ("open_definition", "complete_intake"):              # states where the transition exists: the role is what refuses
            with self.subTest(transition=name):
                with self.assertRaises(PermissionDenied):
                    self.wf.transition(name, "requester", "r1", "r1")
        self.wf.transition("complete_intake", "orchestrator", "o1", "r1")
        for name in ("reopen_definition", "start_run"):
            with self.subTest(transition=name):
                with self.assertRaises(PermissionDenied):
                    self.wf.transition(name, "requester", "r1", "r1")

    def test_a_definition_is_reopened_only_from_intake_done(self):
        with self.assertRaises(WorkflowError):
            self.wf.transition("reopen_definition", "orchestrator", "o1", "r1")      # from init
        self.wf.transition("open_definition", "orchestrator", "o1", "r1")
        with self.assertRaises(WorkflowError):
            self.wf.transition("reopen_definition", "orchestrator", "o1", "r1")      # from definition
        self.wf.transition("complete_definition", "requester", "r1", "r1")
        self.wf.transition("reopen_definition", "orchestrator", "o1", "r1")
        self.assertEqual(self.wf.state, "definition")
        self.wf.transition("complete_definition", "requester", "r1", "r1")
        self.assertEqual(self.wf.state, "intake_done")

    def test_the_old_path_is_untouched(self):
        self.assertEqual(self.wf.allowed_transitions(), ["complete_intake", "open_definition"])
        self.wf.transition("complete_intake", "orchestrator", "o1", "r1")
        self.assertEqual(self.wf.state, "intake_done")
        self.assertEqual(self.wf.allowed_transitions(), ["reopen_definition", "start_run"])

    def test_a_project_in_definition_cannot_start_a_run(self):
        self.wf.transition("open_definition", "orchestrator", "o1", "r1")
        with self.assertRaises(WorkflowError):
            self.wf.transition("start_run", "orchestrator", "o1", "r1")


class ApiTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        answers = dict(S.ANSWERS, project_code=CODE)
        self.assertTrue(api.init_project(self.root, CODE, answers, clock=CLOCK, actor=ORC)["ok"])
        self.project = self.root / CODE

    def definition(self, name, actor):
        return getattr(api, name)(self.project, actor, clock=CLOCK)

    def run_one_stage(self):
        return api.run_pipeline(self.project, loads=W.loads_doc(), engine_inputs=W.inputs_doc(), stop_after=1, run_id="r1", clock=CLOCK, actor=ORC)

    def test_a_run_is_refused_while_the_project_is_being_defined(self):
        self.assertEqual(self.definition("open_definition", ORC)["data"]["workflow_state"], "definition")
        answer = self.run_one_stage()
        self.assertFalse(answer["ok"])
        self.assertEqual(answer["error"]["code"], "in_definition")
        self.assertEqual(api.status(self.project, clock=CLOCK, actor=ORC)["data"]["workflow"]["state"], "definition")

    def test_the_requester_completes_the_definition_and_the_run_then_starts(self):
        self.definition("open_definition", ENG)
        refused = self.definition("complete_definition", ORC)
        self.assertEqual((refused["ok"], refused["error"]["code"]), (False, "permission_denied"))
        self.assertEqual(self.definition("complete_definition", REQ)["data"]["workflow_state"], "intake_done")
        self.assertTrue(self.run_one_stage()["ok"])

    def test_a_project_that_never_opens_the_definition_runs_as_before(self):
        answer = self.run_one_stage()
        self.assertTrue(answer["ok"])
        self.assertEqual(api.status(self.project, clock=CLOCK, actor=ORC)["data"]["workflow"]["state"], "running")

    def test_the_audit_log_records_each_definition_step_and_its_actor(self):
        self.definition("open_definition", ORC)
        self.definition("complete_definition", REQ)
        events = [e for e in EventLog.for_project(self.project, CLOCK).read() if e["action"].startswith("transition:") and "definition" in e["action"]]
        self.assertEqual([(e["action"], e["actor"]["role"], e["result"]) for e in events],
                         [("transition:open_definition", "orchestrator", "ok"), ("transition:complete_definition", "requester", "ok")])


if __name__ == "__main__":
    unittest.main()
