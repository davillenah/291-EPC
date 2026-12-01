"""OPT-16: the small versioned example (`examples/rectangular_grid.json`) is the test, the documentation and the call example of the engine: a grid of 2 rows and 3 columns."""
import json
import unittest
from pathlib import Path

import jsonschema

from epc_arrays import rectangular

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = json.loads((ROOT / "examples" / "rectangular_grid.json").read_text(encoding="utf-8"))
SCHEMA = json.loads((ROOT / "src" / "epc_arrays" / "schema" / "input.schema.json").read_text(encoding="utf-8"))


class Example(unittest.TestCase):
    def test_the_example_is_valid_against_the_input_schema(self):
        jsonschema.validate(EXAMPLE, SCHEMA)

    def test_the_call_gives_the_same_answer_twice_and_the_expected_one(self):
        first, second = ((lambda a: rectangular(a.pop("base"), a.pop("rows"), a.pop("cols"), a.pop("row_spacing"), a.pop("col_spacing"), **{k: v for k, v in a.items() if k != "kind"}))(dict(EXAMPLE)) for _ in range(2))
        self.assertEqual(json.dumps(first, sort_keys=True), json.dumps(second, sort_keys=True))
        self.assertEqual(len(first["items"]) if isinstance(first, dict) else len(first), 6)


if __name__ == "__main__":
    unittest.main()
