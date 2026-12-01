"""OPT-16: the small versioned example (`examples/three_phase_feeder.json`) is the test, the documentation and the call example of the library: a 50 A three-phase feeder of 100 m at 400 V."""
import json
import math
import unittest
from pathlib import Path

from epc_voltage_drop import complies_limit, drop_voltage_three_phase_v, porcentaje

EXAMPLE = Path(__file__).resolve().parents[1] / "examples" / "three_phase_feeder.json"


def call():
    g = json.loads(EXAMPLE.read_text(encoding="utf-8"))
    volts = drop_voltage_three_phase_v(g["i_a"], g["longitud_m"], g["r_ohm_km"], g["x_ohm_km"], g["fp"])
    pct = porcentaje(volts, g["un_v"])
    return {"drop_v": volts, "drop_pct": pct, "complies": complies_limit(pct, g["limite_pct"])}


class Example(unittest.TestCase):
    def test_the_call_gives_the_same_answer_twice(self):
        self.assertEqual(call(), call())

    def test_the_drop_follows_the_textbook_formula(self):
        g = json.loads(EXAMPLE.read_text(encoding="utf-8"))
        sin = math.sqrt(1 - g["fp"] ** 2)
        expected = math.sqrt(3) * g["i_a"] * g["longitud_m"] / 1000.0 * (g["r_ohm_km"] * g["fp"] + g["x_ohm_km"] * sin)
        got = call()
        self.assertAlmostEqual(got["drop_v"], expected, places=6)
        self.assertAlmostEqual(got["drop_pct"], 100.0 * expected / g["un_v"], places=6)
        self.assertTrue(got["complies"])


if __name__ == "__main__":
    unittest.main()
