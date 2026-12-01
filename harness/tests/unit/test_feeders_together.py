"""PRB-05: board feeders that feed together split the head current through the same path the pipeline uses (`board_design.calculate`).

The 'Aurora Sur' run gave 834.9 A on each of two parallel feeders. The engine splits the head current among the feeders marked `together`
that were given no current of their own; a feeder with `load_a` is taken as typed and is never split. These tests pin both rules.
"""
import copy
import unittest

from epc_drawing import board_design as B

DATA = {"board": {"name": "TGBT-01", "voltage_v": 380, "system": "TN-S", "icc_ka": 25, "fp_default": 0.85, "frequency_hz": 50, "project": "P", "feeder_length_m": 20},
        "circuits": [{"tag": "C-01", "description": "ALIMENTADOR", "load": 100, "unit": "A", "topology": "single", "phase": "3F", "length_m": 60, "kind": "mccb"}],
        "titleblock": {}}


def feeder(name, **kw):
    return {"name": name, "source": "Red", "phase": "3F", "length_m": 30, "method": "E", "insulation": "xlpe", "material": "cu", **kw}


def run(feeders):
    data = copy.deepcopy(DATA)
    data["feeders"] = feeders
    return {f["name"]: f for f in B.calculate(data, None)["acometidas"]}


class FeedersTogether(unittest.TestCase):
    def test_two_feeders_together_without_a_current_each_carry_half_the_head(self):
        one = run([feeder("A")])["A"]["Ib"]
        two = run([feeder("A", together=True), feeder("B", together=True)])
        self.assertEqual(two["A"]["Ib"], two["B"]["Ib"])
        self.assertAlmostEqual(two["A"]["Ib"], one / 2, places=1)

    def test_the_same_two_feeders_without_together_each_carry_the_whole_head(self):
        two = run([feeder("A"), feeder("B")])
        self.assertEqual(two["A"]["Ib"], two["B"]["Ib"])
        self.assertAlmostEqual(two["A"]["Ib"], run([feeder("A")])["A"]["Ib"], places=1)

    def test_a_typed_current_is_never_split(self):
        out = run([feeder("A", together=True, load_a=300.0), feeder("B", together=True, load_a=300.0)])
        self.assertEqual((out["A"]["Ib"], out["B"]["Ib"]), (300.0, 300.0))     # the Aurora Sur case: both typed with the full head current


if __name__ == "__main__":
    unittest.main()
