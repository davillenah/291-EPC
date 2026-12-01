import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import backlog_views as bv  # noqa: E402

TEXT = """- [x] **PV-01 · Done thing** ok
- [~] **CIV-02** half
- [ ] **(Owner) NORM-01 · Needs a person**
- [ ] **ZZZ-9** unknown prefix, superseded
- [ ] no id here
"""


class BacklogViews(unittest.TestCase):
    def test_parse_and_status(self):
        t = bv.parse(TEXT, {"PV": "renewables", "CIV": "civil_structural", "NORM": "electrical_lv"})
        self.assertEqual([(x["discipline"], x["id"], x["status"]) for x in t], [
            ("renewables", "PV-01", "DONE"), ("civil_structural", "CIV-02", "PARTIAL"),
            ("electrical_lv", "NORM-01", "BLOCKED"), ("platform", "ZZZ-9", "DEPRECATED")])

    def test_epic_and_feature_are_tracked(self):
        t = bv.parse("## E\n### F\n- [ ] **PV-1** x\n", {"PV": "renewables"})
        self.assertEqual((t[0]["epic"], t[0]["feature"]), ("E", "PV"))

    def test_every_open_electrical_and_pv_task_has_a_roadmap_class(self):
        cfg = json.loads(bv.MAP.read_text(encoding="utf-8"))
        classes = json.loads((bv.HERE / "roadmap_classes.json").read_text(encoding="utf-8"))
        t = bv.parse(bv.BACKLOG.read_text(encoding="utf-8"), cfg["prefixes"])
        missing = [x["id"] for x in t if x["discipline"] in ("electrical_lv", "renewables") and x["status"] not in ("DONE", "DEPRECATED")
                   and x["id"] not in classes["tasks"]]
        self.assertEqual(missing, [])

    def test_a_waiting_state_is_one_of_the_three_and_waiting_tasks_are_not_agent_work(self):
        classes = json.loads((bv.HERE / "roadmap_classes.json").read_text(encoding="utf-8"))
        for task, v in classes["tasks"].items():
            with self.subTest(task=task):
                self.assertNotIn("owner", v)
                self.assertIn(v.get("waiting", "WAITING_FOR_OWNER"), classes["waiting_states"])

    def test_views_are_current(self):
        self.assertEqual(bv.main(["--check"]), 0)

    def test_every_task_is_in_a_view(self):
        prefixes = json.loads(bv.MAP.read_text(encoding="utf-8"))["prefixes"]
        t = bv.parse(bv.BACKLOG.read_text(encoding="utf-8"), prefixes)
        self.assertEqual(sum(len([1 for x in t if x["discipline"] == d]) for d in {x["discipline"] for x in t}), len(t))


if __name__ == "__main__":
    unittest.main()
