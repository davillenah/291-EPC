"""Dead load and force sensitivity of a PV structure: arithmetic checked by hand."""
import unittest

import epc_structures as S
from epc_structures import StructuresError


class DeadLoad(unittest.TestCase):
    def test_the_modules_weigh_their_count_times_the_mass_and_per_metre_with_a_length(self):
        out = S.dead_load(38.3, 52, length_m=134.0)
        self.assertEqual((out["total_module_mass_kg"], out["per_metre_kg"]), (1991.6, 14.86))        # 38.3 x 52 = 1991.6; 1991.6 / 134 = 14.863
        self.assertEqual((out["racking_kg"], out["total_kg"]), (None, None))                           # a racking not given is not estimated
        self.assertEqual(out["label"], "Research-Derived, Pending Verification")

    def test_a_racking_given_is_added(self):
        out = S.dead_load(38.3, 52, racking_kg=500.0)
        self.assertEqual((out["racking_kg"], out["total_kg"], out["per_metre_kg"]), (500.0, 2491.6, None))

    def test_bad_inputs_are_refused(self):
        for args, kw in (((0, 52), {}), ((38.3, 0), {}), ((38.3, 52), {"length_m": 0}), ((38.3, 52), {"racking_kg": -1}), ((True, 52), {})):
            with self.assertRaises(StructuresError, msg=(args, kw)):
                S.dead_load(*args, **kw)


class Sensitivity(unittest.TestCase):
    GEOMETRY = {"area_m2": 10.0, "tilt_deg": 30.0}

    def test_the_force_grows_with_the_coefficient_and_follows_f_equals_q_cp_a(self):
        out = S.force_sensitivity(1000.0, self.GEOMETRY, [0.5, 1.0, 2.0])
        self.assertEqual([r["normal_n"] for r in out["rows"]], [5000.0, 10000.0, 20000.0])
        self.assertAlmostEqual(out["rows"][1]["vertical_n"], 10000.0 * 0.8660254, delta=0.05)
        self.assertAlmostEqual(out["rows"][1]["horizontal_n"], 5000.0, delta=0.05)

    def test_an_empty_list_or_a_bad_coefficient_is_refused(self):
        for cps in ([], [0], [-1.0], ["x"]):
            with self.assertRaises(StructuresError, msg=cps):
                S.force_sensitivity(1000.0, self.GEOMETRY, cps)


if __name__ == "__main__":
    unittest.main()
