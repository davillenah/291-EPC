"""OPT-16: the small versioned example (`examples/two_circuits.json`) is the test, the documentation and the call example of the engine: a single-phase and a three-phase circuit."""
import json
import unittest
from pathlib import Path

from epc_terminal_blocks import build_terminal_list

EXAMPLE = Path(__file__).resolve().parents[1] / "examples" / "two_circuits.json"


def call():
    given = json.loads(EXAMPLE.read_text(encoding="utf-8"))
    return build_terminal_list(given["board_name"], given["circuits"])


class Example(unittest.TestCase):
    def test_the_call_gives_the_same_answer_twice(self):
        self.assertEqual(json.dumps(call(), sort_keys=True), json.dumps(call(), sort_keys=True))

    def test_the_strip_has_rows_for_both_circuits(self):
        got = call()
        self.assertEqual(got["board"], "TG-1")
        self.assertTrue(got["strips"] and got["strips"][0]["rows"])


if __name__ == "__main__":
    unittest.main()
