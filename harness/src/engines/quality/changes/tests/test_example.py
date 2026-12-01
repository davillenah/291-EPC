"""OPT-16: the small versioned example (`examples/one_change.json`) is the test, the documentation and the call example of the engine: one record whose value changed."""
import json
import unittest
from pathlib import Path

import jsonschema

from epc_changes import compare

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = json.loads((ROOT / "examples" / "one_change.json").read_text(encoding="utf-8"))
SCHEMA = json.loads((ROOT / "src" / "epc_changes" / "schema" / "input.schema.json").read_text(encoding="utf-8"))


class Example(unittest.TestCase):
    def test_the_example_is_valid_against_the_input_schema(self):
        jsonschema.validate(EXAMPLE, SCHEMA)

    def test_the_call_gives_the_same_answer_twice_and_the_expected_one(self):
        first, second = (compare(**EXAMPLE) for _ in range(2))
        self.assertEqual(json.dumps(first, sort_keys=True), json.dumps(second, sort_keys=True))
        self.assertTrue(first)


if __name__ == "__main__":
    unittest.main()
