"""PV-21: an inverter efficiency curve in the yield. Research-Derived, Pending Verification (data/inverter_efficiency_reference.json); the tests check the interpolation, the holding, the clipping, the refusals and that no curve changes nothing."""
import copy
import unittest

import epc_pv
import test_pv as T
from epc_pv import PvError, inverter_weighted_efficiency, run
from epc_pv import inverter_curve as IC

CURVE = {"load_fraction": [0.1, 0.5, 1.0], "efficiency_pct": [90.0, 98.0, 96.0]}


class Curve(unittest.TestCase):
    def test_the_efficiency_is_linear_between_points_and_held_outside(self):
        self.assertAlmostEqual(IC.efficiency(0.3, CURVE), 0.94)
        self.assertAlmostEqual(IC.efficiency(0.75, CURVE), 0.97)
        self.assertEqual(IC.efficiency(0.01, CURVE), 0.90)
        self.assertEqual(IC.efficiency(2.0, CURVE), 0.96)

    def test_ac_follows_the_curve_and_is_zero_without_dc(self):
        self.assertEqual(IC.ac_w(0, 1000, CURVE), 0.0)
        got = IC.ac_w(500, 1000, CURVE)
        self.assertAlmostEqual(got / 500, IC.efficiency(got / 1000, CURVE), places=6)
        self.assertEqual(IC.ac_w(500, 1000, CURVE), IC.ac_w(500, 1000, copy.deepcopy(CURVE)))

    def test_dc_above_the_rating_gives_more_than_the_rating_before_the_limit(self):
        self.assertGreater(IC.ac_w(1500, 1000, CURVE), 1000)

    def test_bad_curves_are_refused_in_both_languages(self):
        for bad in ([], {"load_fraction": [0.5], "efficiency_pct": [90]}, {"load_fraction": [0.5, 0.2], "efficiency_pct": [90, 91]},
                    {"load_fraction": [0.1, 0.5], "efficiency_pct": [90, 120]}, {"load_fraction": [0.1, "x"], "efficiency_pct": [90, 91]}, {"load_fraction": [0.1, 0.5], "efficiency_pct": [90]}):
            with self.subTest(bad=bad), self.assertRaises(PvError) as ctx:
                IC.validate(bad)
            self.assertTrue(ctx.exception.en and ctx.exception.es)


def ac_kwh(curve):
    d = T.doc()
    if curve is not None:
        d["arrays"][0]["inverter"]["efficiency_curve"] = curve
    return run(d).as_dict()["arrays"][0]["ac_kwh"]


class InTheYield(unittest.TestCase):
    def test_without_a_curve_nothing_changes(self):
        self.assertEqual(ac_kwh(None), run(T.doc()).as_dict()["arrays"][0]["ac_kwh"])

    def test_a_flat_curve_scales_the_energy_and_a_bad_curve_refuses_the_run(self):
        flat90, flat80 = {"load_fraction": [0.01, 1.0], "efficiency_pct": [90, 90]}, {"load_fraction": [0.01, 1.0], "efficiency_pct": [80, 80]}
        self.assertGreater(ac_kwh(flat90), ac_kwh(flat80))
        with self.assertRaises(PvError):
            ac_kwh({"load_fraction": [0.5], "efficiency_pct": [90]})


class Weighted(unittest.TestCase):
    def test_the_weights_add_to_one_and_a_flat_curve_gives_its_value(self):
        ref = epc_pv.inverter_efficiency_reference()
        for kind, table in ref["weights"].items():
            self.assertAlmostEqual(sum(table.values()), 1.0, msg=kind)
        flat = {"load_fraction": [0.05, 1.0], "efficiency_pct": [97.0, 97.0]}
        for kind in ("eu", "cec"):
            got = inverter_weighted_efficiency(flat, kind)
            self.assertEqual(got["efficiency_pct"], 97.0)
            self.assertEqual(got["label"], "Research-Derived, Pending Verification")

    def test_the_eu_value_of_a_curve_is_the_weighted_sum(self):
        c = {"load_fraction": [0.05, 0.1, 0.2, 0.3, 0.5, 1.0], "efficiency_pct": [90, 92, 95, 96, 98, 97]}
        want = 0.03 * 90 + 0.06 * 92 + 0.13 * 95 + 0.10 * 96 + 0.48 * 98 + 0.20 * 97
        self.assertAlmostEqual(inverter_weighted_efficiency(c, "eu")["efficiency_pct"], round(want, 2))

    def test_an_unknown_kind_or_a_bad_curve_is_refused(self):
        with self.assertRaises(PvError):
            inverter_weighted_efficiency(CURVE, "xx")
        with self.assertRaises(PvError):
            inverter_weighted_efficiency({}, "eu")


if __name__ == "__main__":
    unittest.main()
