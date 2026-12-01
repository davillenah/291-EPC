"""OPT-16: the small versioned example (`examples/office_report.json`) is the test, the documentation and the call example of the engine: the circuits and design basis of one board."""
import copy
import json
import unittest
from pathlib import Path

import jsonschema

from epc_descriptive_report import build_descriptive_report

ROOT = Path(__file__).resolve().parents[1]
FILE = ROOT / "examples" / "office_report.json"
SCHEMA = json.loads((ROOT / "src" / "epc_descriptive_report" / "schema" / "input.schema.json").read_text(encoding="utf-8"))


class Example(unittest.TestCase):
    def setUp(self):
        self.example = json.loads(FILE.read_text(encoding="utf-8"))

    def test_the_example_is_valid_against_the_input_schema(self):
        jsonschema.validate(self.example, SCHEMA)

    def test_the_call_gives_the_same_answer_twice_and_the_expected_one(self):
        EXAMPLE = self.example
        first, second = (build_descriptive_report(**EXAMPLE) for _ in range(2))
        self.assertEqual(json.dumps(first, sort_keys=True), json.dumps(second, sort_keys=True))
        self.assertEqual(first["status"], "draft")


if __name__ == "__main__":
    unittest.main()
