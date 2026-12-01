"""OPT-16: the small versioned example (`examples/small_office.json`) is the test, the documentation and the call example of the engine: one office with a wall and a west window."""
import json
import unittest
from pathlib import Path

import jsonschema

from epc_hvac import run

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "examples" / "small_office.json"


class Example(unittest.TestCase):
    def test_the_example_is_valid_against_the_input_schema(self):
        schema = json.loads((ROOT / "src" / "epc_hvac" / "schema" / "input.schema.json").read_text(encoding="utf-8"))
        jsonschema.validate(json.loads(EXAMPLE.read_text(encoding="utf-8")), schema)

    def test_the_call_gives_the_same_answer_twice(self):
        a, b = (json.dumps(run(EXAMPLE.read_bytes()).as_dict(), sort_keys=True) for _ in range(2))
        self.assertEqual(a, b)
        self.assertEqual(json.loads(a)["counts"]["spaces"], 1)


if __name__ == "__main__":
    unittest.main()
