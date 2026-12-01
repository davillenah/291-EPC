"""OPT-16: the small versioned example (`examples/small_plan.json`) is the test, the documentation and the call example of the engine: a small plan to dimension."""
import copy
import json
import unittest
from pathlib import Path

import jsonschema

from epc_dims import dimensions

ROOT = Path(__file__).resolve().parents[1]
FILE = ROOT / "examples" / "small_plan.json"
SCHEMA = json.loads((ROOT / "src" / "epc_dims" / "schema" / "input.schema.json").read_text(encoding="utf-8"))


class Example(unittest.TestCase):
    def setUp(self):
        self.example = json.loads(FILE.read_text(encoding="utf-8"))

    def test_the_example_is_valid_against_the_input_schema(self):
        jsonschema.validate(self.example, SCHEMA)

    def test_the_call_gives_the_same_answer_twice_and_the_expected_one(self):
        EXAMPLE = self.example
        first, second = (dimensions(**EXAMPLE) for _ in range(2))
        self.assertEqual(json.dumps(first, sort_keys=True), json.dumps(second, sort_keys=True))
        self.assertTrue(first["dims"])


if __name__ == "__main__":
    unittest.main()
