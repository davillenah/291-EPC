"""OPT-16: the small versioned example (`examples/small_demand.json`) is the test, the documentation and the call example of the engine: a 400 kVA demand at 400 V with 25 % reserve."""
import json
import unittest
from pathlib import Path

from epc_transformer_sizing import size_transformer

EXAMPLE = Path(__file__).resolve().parents[1] / "examples" / "small_demand.json"


def call():
    return size_transformer(**json.loads(EXAMPLE.read_text(encoding="utf-8")))


class Example(unittest.TestCase):
    def test_the_call_gives_the_same_answer_twice(self):
        self.assertEqual(json.dumps(call(), sort_keys=True), json.dumps(call(), sort_keys=True))

    def test_the_rating_covers_the_demand_with_the_reserve(self):
        got = call()
        self.assertGreaterEqual(got["rating_kva"], got["required_kva"])
        self.assertEqual(got["required_kva"], 500.0)
        self.assertLessEqual(got["loading_pct"], 100.0)


if __name__ == "__main__":
    unittest.main()
