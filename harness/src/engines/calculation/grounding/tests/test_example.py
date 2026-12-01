"""OPT-16: the small versioned example (`examples/rod_electrodes.json`) is the test, the documentation and the call example of the library: two identical rods driven in soil of 100 ohm.m."""
import json
import unittest
from pathlib import Path

from epc_grounding import resistance_parallel, resistance_rod

EXAMPLE = Path(__file__).resolve().parents[1] / "examples" / "rod_electrodes.json"


def call():
    g = json.loads(EXAMPLE.read_text(encoding="utf-8"))
    one = resistance_rod(g["rho_ohm_m"], g["rod_length_m"], g["rod_diameter_m"])
    return {"one_rod_ohm": one, "all_rods_ohm": resistance_parallel([one] * g["rods"])}


class Example(unittest.TestCase):
    def test_the_call_gives_the_same_answer_twice(self):
        self.assertEqual(call(), call())

    def test_rods_far_enough_apart_halve_the_resistance_of_two_equal_rods(self):
        got = call()
        self.assertGreater(got["one_rod_ohm"], 0.0)
        self.assertAlmostEqual(got["all_rods_ohm"], got["one_rod_ohm"] / 2.0, places=9)


if __name__ == "__main__":
    unittest.main()
