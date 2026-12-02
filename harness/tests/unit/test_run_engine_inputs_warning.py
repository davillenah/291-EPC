"""AUD-05: the messages a run adds for `engine_inputs` leave out the combination that the run itself refuses (the run-level test is in test_mcp_parity)."""
import unittest

from disciplines.electrical_lv.intake import engine_inputs_guide as G


class RunWarning(unittest.TestCase):
    def test_the_shape_problems_a_run_shows_leave_out_derived_twice(self):
        problems = G.check({"hvaq": {"a": 1}, "building": {"luminaires": [{"id": "L"}], "floors": [{"id": "PB"}]}, "lighting": {"a": 1}})
        shown = [p["message"] for p in problems if p["code"] != "derived_twice"]
        self.assertEqual(len(shown), 1)
        self.assertIn("hvaq", shown[0])


if __name__ == "__main__":
    unittest.main()
