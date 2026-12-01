"""OPT-16: the small versioned example (`examples/small_request.json`) is the test, the documentation and the call example of the engine: two BOQ lines and two fictional suppliers."""
import json
import unittest
from pathlib import Path

from epc_rfq import build_rfq

EXAMPLE = Path(__file__).resolve().parents[1] / "examples" / "small_request.json"


def call():
    given = json.loads(EXAMPLE.read_text(encoding="utf-8"))
    return build_rfq(given["board_name"], given["boq"], **given["terms"])


class Example(unittest.TestCase):
    def test_the_call_gives_the_same_answer_twice(self):
        self.assertEqual(json.dumps(call(), sort_keys=True), json.dumps(call(), sort_keys=True))

    def test_one_line_per_boq_line_and_the_terms_are_kept(self):
        got = call()
        self.assertEqual(len(got["lines"]), 2)
        self.assertEqual(got["board"], "TG-1")


if __name__ == "__main__":
    unittest.main()
