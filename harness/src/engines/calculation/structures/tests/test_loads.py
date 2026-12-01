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


class Trace(unittest.TestCase):
    """The answers carry the numbers a memorandum needs to show the substitution: it can be redone from what is returned."""

    def test_the_asce_pressure_can_be_redone_from_the_answer(self):
        r = S.asce_velocity_pressure(45.0, 7.2, "C")
        kz = 2.01 * (r["effective_height_m"] / r["zg_m"]) ** (2.0 / r["alpha"])
        self.assertAlmostEqual(kz, r["kz"], places=4)
        self.assertAlmostEqual(r["q_coefficient"] * r["kz"] * r["kzt"] * r["kd"] * r["ke"] * r["basic_speed_ms"] ** 2, r["q_pa"], delta=0.01)
        self.assertEqual(r["q_pa"], 985.54)                                               # the benchmark of the reference project

    def test_the_en_pressure_can_be_redone_from_the_answer(self):
        import math
        r = S.en_velocity_pressure(30.0, 6.0, "II")
        vm = r["kr"] * math.log(r["effective_height_m"] / r["z0_m"]) * r["orography_c0"] * r["directional_factor"] * r["season_factor"] * r["basic_speed_ms"]
        self.assertAlmostEqual(vm, r["vm_ms"], places=3)
        self.assertAlmostEqual((1.0 + r["peak_factor_k"] * r["iv"]) * 0.5 * r["air_density_kg_m3"] * r["vm_ms"] ** 2, r["qp_pa"], delta=0.02)

    def test_the_stability_returns_every_input_it_used(self):
        r = S.stability(19530.9, 78280.49, 135585.79, wind_height_m=6.3258, base_width_m=1.0, weight_lever_m=0.5, uplift_lever_m=0.5, friction=0.3, gamma_g=0.9, gamma_w=1.5, supports_per_line=28)
        i = r["inputs"]
        for key in ("weight_n", "horizontal_n", "uplift_n", "wind_height_m", "base_width_m", "weight_lever_m", "uplift_lever_m", "friction", "gamma_g", "gamma_w", "supports_per_line"):
            self.assertIn(key, i, key)
        m_over = i["gamma_w"] * (i["horizontal_n"] * i["wind_height_m"] + i["uplift_n"] * i["uplift_lever_m"])
        self.assertEqual(round(m_over, 2), r["checks"]["overturning"]["demand_nm"])


if __name__ == "__main__":
    unittest.main()
