"""OPT-16: the small versioned example (`examples/small_plant.json`) is the test, the documentation and the call example of the engine: 2 days of synthetic weather, one array of 60 modules."""
import json
import unittest
from pathlib import Path

import jsonschema

from epc_pv import run

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "examples" / "small_plant.json"


class Example(unittest.TestCase):
    def test_the_example_is_valid_against_the_input_schema(self):
        schema = json.loads((ROOT / "src" / "epc_pv" / "schema" / "input.schema.json").read_text(encoding="utf-8"))
        jsonschema.validate(json.loads(EXAMPLE.read_text(encoding="utf-8")), schema)

    def test_the_call_gives_the_same_answer_twice_and_a_plausible_plant(self):
        a, b = (run(EXAMPLE.read_bytes()).as_dict() for _ in range(2))
        self.assertEqual(json.dumps(a, sort_keys=True), json.dumps(b, sort_keys=True))
        self.assertEqual(a["counts"]["arrays"], 1)
        self.assertGreater(a["totals"]["ac_kwh"], 0.0)
        self.assertGreaterEqual(a["arrays"][0]["modules"], 60)


if __name__ == "__main__":
    unittest.main()
