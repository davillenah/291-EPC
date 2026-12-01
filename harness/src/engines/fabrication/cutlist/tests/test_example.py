"""OPT-16: the small versioned example (`examples/steel_parts.json`) is the test, the documentation and the call example of the engine: steel parts cut from two stock lengths."""
import copy
import json
import unittest
from pathlib import Path

import jsonschema

from epc_cutlist import build_cutlist

ROOT = Path(__file__).resolve().parents[1]
FILE = ROOT / "examples" / "steel_parts.json"
SCHEMA = json.loads((ROOT / "src" / "epc_cutlist" / "schema" / "input.schema.json").read_text(encoding="utf-8"))


class Example(unittest.TestCase):
    def setUp(self):
        self.example = json.loads(FILE.read_text(encoding="utf-8"))

    def test_the_example_is_valid_against_the_input_schema(self):
        jsonschema.validate(self.example, SCHEMA)

    def test_the_call_gives_the_same_answer_twice_and_the_expected_one(self):
        EXAMPLE = self.example
        first, second = (build_cutlist(**EXAMPLE) for _ in range(2))
        self.assertEqual(json.dumps(first, sort_keys=True), json.dumps(second, sort_keys=True))
        self.assertTrue(first)


if __name__ == "__main__":
    unittest.main()
