"""OPT-16: the small versioned example (`examples/small_board.json`) is the test, the documentation and the call example of the engine: a board of two circuits and 5 % wastage."""
import json
import unittest
from pathlib import Path

from epc_boq import build_boq

EXAMPLE = Path(__file__).resolve().parents[1] / "examples" / "small_board.json"


def call():
    given = json.loads(EXAMPLE.read_text(encoding="utf-8"))
    return build_boq(given["board_name"], given["circuits"], allowance_pct=given["allowance_pct"])


class Example(unittest.TestCase):
    def test_the_call_gives_the_same_answer_twice(self):
        self.assertEqual(json.dumps(call(), sort_keys=True), json.dumps(call(), sort_keys=True))

    def test_the_answer_lists_the_cables_and_devices_of_the_two_circuits(self):
        got = call()
        self.assertEqual((got["board"], got["allowance_pct"]), ("TG-1", 5))
        self.assertGreaterEqual(got["totals"]["devices"], 2)
        self.assertGreater(got["totals"]["cable_m"], 50.0)


if __name__ == "__main__":
    unittest.main()
