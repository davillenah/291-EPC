"""ADR-0054, tranche 1, slice S7 (DFN-02, DFN-01): the landing page for a project of the new flow.

The page checks the whole form at once (every discipline, every missing or wrong item, in English and Spanish), creates the project in the Definition state WITHOUT running it, stores what the
form built, and `ready` completes the definition (the requester) and only then starts the run. The old flow is untouched: it checks as before and runs on submit.
"""
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

LANDING = Path(__file__).resolve().parents[2] / "tools" / "landing"
sys.path.insert(0, str(LANDING))
import definition  # noqa: E402
import pv  # noqa: E402
import runner  # noqa: E402
import server  # noqa: E402

CODE = "DEF-LAND"
BASE = {"client.name": "Invented client (fictional)", "site.address": "Invented place", "site.installation_type": "PV plant on a roof", "supply.voltage.value": "380", "supply.voltage.unit": "V",
        "supply.earthing_system": "TN", "supply.short_circuit_level.value": "10", "supply.short_circuit_level.unit": "kA", "supply.short_circuit_level.origin": "invented",
        "language": "en", "pv.mode": "rooftop", "pv.latitude_deg": "-34.61", "pv.longitude_deg": "-58.95", "pv.roof_width_m": "48", "pv.roof_slope_m": "30"}
NEW = {"definition.flow": "definition", "definition.connection_type": "grid_tied", "definition.structural_intent.scope": "analysis_only"}


def payload(folder, **answers):
    return {"discipline": ["electrical", "pv"], "folder": str(Path(folder) / CODE), "request": "a roof plant", "answers": dict(BASE, **answers)}


class CheckAllTests(unittest.TestCase):
    def test_every_group_is_reported_not_only_the_first(self):
        flat = {"pv.mode": "ground", "pv.latitude_deg": "-34.6", "pv.longitude_deg": "-58.4", "pv.station_width_m": "1", "pv.dc_cable_length_m": "30"}
        problems = pv.check_all(flat)
        self.assertGreater(len(problems), 1)
        self.assertEqual(problems[0], pv.check(flat))                       # the first one is what `check` answers
        self.assertEqual({p["code"] for p in problems}, {"pv_missing"})

    def test_a_clean_form_has_no_problem(self):
        self.assertEqual(pv.check_all({"pv.mode": "rooftop", "pv.latitude_deg": "-34.6", "pv.longitude_deg": "-58.4", "pv.roof_width_m": "48", "pv.roof_slope_m": "30"}), [])


class PageCheckTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def test_the_check_answers_for_every_discipline_at_once(self):
        bad = dict(BASE, **{"pv.roof_width_m": "", "client.name": ""})
        report = server.handle(self.root, payload(self.root, **bad), False)
        self.assertEqual(report["results"]["electrical"]["state"], "invalid")
        self.assertEqual(report["results"]["pv"]["state"], "invalid")             # before: the electrical errors were hidden while the plant was invalid

    def test_the_new_flow_lists_everything_that_is_missing_in_both_languages(self):
        report = server.handle(self.root, payload(self.root, **{"client.name": "", "pv.roof_width_m": "", "definition.flow": "definition"}), False)
        problems = report["definition"]["problems"]
        codes = {(p["discipline"], p["code"]) for p in problems}
        self.assertIn(("pv", "pv_missing"), codes)
        self.assertIn(("electrical", "form"), codes)
        self.assertEqual({p["detail"] for p in problems if p["code"] == "definition_missing"}, {"definition.connection_type", "definition.structural_intent.scope"})
        for p in problems:
            self.assertTrue(p["text"]["en"] and p["text"]["es"], p)

    def test_the_connection_type_and_the_scope_may_be_answered_unknown(self):
        report = server.handle(self.root, payload(self.root, **{"definition.flow": "definition", "definition.unknown": "definition.connection_type, definition.structural_intent.scope"}), False)
        self.assertEqual(report["definition"]["problems"], [])
        self.assertEqual(report["definition"]["unknown"], ["definition.connection_type", "definition.structural_intent.scope"])

    def test_the_old_flow_has_no_definition_report(self):
        report = server.handle(self.root, payload(self.root), False)
        self.assertNotIn("definition", report)
        self.assertEqual({r["state"] for r in report["results"].values()}, {"valid"})


class NewFlowLifecycleTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.started = []
        for target, value in ((mock.patch.object(pv, "fetch_weather", return_value="{}"), None), (mock.patch.object(runner, "start", side_effect=lambda *a: self.started.append(a) or "job-1"), None)):
            target.start()
            self.addCleanup(target.stop)

    def state(self):
        from disciplines.electrical_lv.store import ProjectStore
        record = ProjectStore(self.root / CODE).read_workflow()
        return record["state"] if record else "init"                # a project that never changed state has no workflow record yet

    def test_submit_creates_the_project_in_definition_and_does_not_run_it(self):
        report = server.handle(self.root, payload(self.root, **NEW), True)
        self.assertEqual(report["results"]["electrical"]["state"], "created")
        self.assertIsNone(report["job"])
        self.assertEqual(self.started, [])
        self.assertEqual(self.state(), "definition")
        inputs = self.root / CODE / "inputs"
        self.assertTrue((inputs / "loads" / "loads.json").is_file() and (inputs / "engine_inputs.json").is_file())

    def test_ready_with_a_gap_changes_nothing_and_with_none_completes_the_definition_and_starts_the_run(self):
        server.handle(self.root, payload(self.root, **NEW), True)
        gap = server.ready(self.root, payload(self.root, **dict(NEW, **{"pv.roof_width_m": ""})))
        self.assertEqual(gap["state"], "incomplete")
        self.assertTrue(any(p["code"] == "pv_missing" for p in gap["definition"]["problems"]))
        self.assertEqual((self.state(), self.started), ("definition", []))
        done = server.ready(self.root, payload(self.root, **NEW))
        self.assertEqual((done["state"], done["job"]), ("started", "job-1"))
        self.assertEqual(self.state(), "intake_done")
        self.assertEqual(len(self.started), 1)

    def test_ready_is_for_the_new_flow_only(self):
        self.assertEqual(server.ready(self.root, payload(self.root))["state"], "refused")

    def test_the_old_flow_still_runs_on_submit(self):
        report = server.handle(self.root, payload(self.root), True)
        self.assertEqual(report["job"], "job-1")
        self.assertEqual(len(self.started), 1)
        self.assertEqual(self.state(), "init")


if __name__ == "__main__":
    unittest.main()
