"""The structures engine (research-derived, pending verification): each formula against an independent closed form, the invariants of the statics, the refusals in both languages and the memorandum."""
import json
import math
import unittest
from pathlib import Path

import epc_structures as S
from epc_structures import StructuresError

EXAMPLE = Path(__file__).resolve().parents[1] / "examples" / "wind_table.json"


class WindPressure(unittest.TestCase):
    def test_en_pressure_follows_the_closed_form(self):
        got = S.en_velocity_pressure(30.0, 10.0, "II")
        kr = 0.19 * (0.05 / 0.05) ** 0.07
        cr = kr * math.log(10.0 / 0.05)
        iv = 1.0 / math.log(10.0 / 0.05)
        qp = (1 + 7 * iv) * 0.5 * 1.25 * (cr * 30.0) ** 2
        self.assertAlmostEqual(got["qp_pa"], qp, delta=0.01)
        self.assertAlmostEqual(got["vm_ms"], cr * 30.0, delta=1e-3)
        self.assertEqual((got["label"], got["status"]), ("Research-Derived, Pending Verification", "pending review"))

    def test_the_pressure_grows_with_height_and_with_a_rougher_terrain_it_is_lower_near_the_ground(self):
        low, high = S.en_velocity_pressure(30, 3, "II")["qp_pa"], S.en_velocity_pressure(30, 12, "II")["qp_pa"]
        self.assertLess(low, high)
        self.assertLess(S.en_velocity_pressure(30, 10, "IV")["qp_pa"], S.en_velocity_pressure(30, 10, "I")["qp_pa"])

    def test_below_the_minimum_height_the_minimum_height_is_used(self):
        got = S.en_velocity_pressure(30, 0.5, "III")
        self.assertEqual(got["effective_height_m"], 5.0)

    def test_asce_pressure_follows_the_closed_form(self):
        got = S.asce_velocity_pressure(40.0, 10.0, "C")
        kz = 2.01 * (10.0 / 274.32) ** (2 / 9.5)
        self.assertAlmostEqual(got["q_pa"], 0.613 * kz * 0.85 * 40.0 ** 2, delta=0.01)
        self.assertEqual(S.asce_velocity_pressure(40, 1.0, "B")["effective_height_m"], 4.572)

    def test_the_pressure_is_proportional_to_the_square_of_the_speed(self):
        a, b = S.asce_velocity_pressure(20, 8, "B")["q_pa"], S.asce_velocity_pressure(40, 8, "B")["q_pa"]
        self.assertAlmostEqual(b / a, 4.0, places=3)

    def test_forces_are_pressure_times_coefficient_times_area_with_tilt_components(self):
        g = S.table_geometry(6.0, 1.5, 134.0, 30.0)
        self.assertAlmostEqual(g["area_m2"], 201.0)
        self.assertAlmostEqual(g["highest_edge_height_m"], 6.0 + 1.5 * 0.5, places=3)
        f = S.table_wind_forces(500.0, 0.8, 1.2, g)["cases"]
        self.assertAlmostEqual(f["suction"]["normal_n"], 500 * 1.2 * 201.0, delta=0.1)
        self.assertAlmostEqual(f["suction"]["vertical_n"], f["suction"]["normal_n"] * math.cos(math.radians(30)), delta=0.1)
        self.assertAlmostEqual(f["pressure"]["horizontal_n"], f["pressure"]["normal_n"] * 0.5, delta=0.1)


class Stability(unittest.TestCase):
    BASE = dict(wind_height_m=6.5, base_width_m=1.0, weight_lever_m=0.5, uplift_lever_m=0.5, friction=0.3, gamma_g=0.9, gamma_w=1.5)

    def run_(self, weight, h, u, **kw):
        return S.stability(weight, h, u, **dict(self.BASE, **kw))

    def test_no_wind_means_zero_utilisation_and_no_ballast(self):
        got = self.run_(10000.0, 0.0, 0.0)
        self.assertTrue(all(c["ok"] and c["utilisation"] == 0 for c in got["checks"].values()))
        self.assertEqual((got["required_ballast_kg"], got["governing"]), (0.0, None))

    def test_the_closed_forms_of_the_three_checks(self):
        got = self.run_(10000.0, 2000.0, 5000.0)["checks"]
        self.assertAlmostEqual(got["sliding"]["capacity_n"], 0.3 * (0.9 * 10000 - 1.5 * 5000), delta=0.01) if 0.9 * 10000 > 1.5 * 5000 else self.assertEqual(got["sliding"]["capacity_n"], 0.0)
        self.assertAlmostEqual(got["overturning"]["demand_nm"], 1.5 * (2000 * 6.5 + 5000 * 0.5), delta=0.01)
        self.assertAlmostEqual(got["overturning"]["capacity_nm"], 0.9 * 10000 * 0.5, delta=0.01)
        self.assertAlmostEqual(got["uplift"]["utilisation"], 1.5 * 5000 / (0.9 * 10000), places=4)

    def test_the_ballast_asked_makes_every_check_pass(self):
        first = self.run_(10000.0, 3000.0, 9000.0)
        self.assertFalse(all(c["ok"] for c in first["checks"].values()))
        extra = first["required_ballast_kg"] * 9.80665
        second = self.run_(10000.0 + extra * 1.0001, 3000.0, 9000.0)
        self.assertTrue(all(c["ok"] for c in second["checks"].values()), second["checks"])

    def test_more_weight_never_makes_a_check_worse(self):
        light, heavy = self.run_(10000.0, 3000.0, 9000.0), self.run_(40000.0, 3000.0, 9000.0)
        rank = lambda u: float("inf") if u is None else u            # noqa: E731  None means no capacity at all: worse than any number
        for k in light["checks"]:
            self.assertLessEqual(rank(heavy["checks"][k]["utilisation"]), rank(light["checks"][k]["utilisation"]))

    def test_support_tension_is_shared_between_the_supports_of_the_line(self):
        one, many = self.run_(1000.0, 4000.0, 6000.0), self.run_(1000.0, 4000.0, 6000.0, supports_per_line=4)
        self.assertAlmostEqual(many["per_support_tension_n"], one["windward_line_tension_n"] / 4, delta=0.01)

    def test_no_capacity_is_none_not_infinity_and_every_result_is_plain_json(self):
        got = self.run_(10000.0, 2000.0, 15000.0)                      # uplift beyond the weight: no friction left
        self.assertIsNone(got["checks"]["sliding"]["utilisation"])
        self.assertFalse(got["checks"]["sliding"]["ok"])
        json.dumps(got, allow_nan=False)
        none = self.run_(10000.0, 0.0, 0.0)
        json.dumps(none, allow_nan=False)

    def test_a_weight_on_the_leeward_edge_needs_a_ballast_lever(self):
        with self.assertRaises(StructuresError):
            self.run_(10000.0, 2000.0, 1000.0, weight_lever_m=0.0)
        self.assertGreaterEqual(self.run_(10000.0, 2000.0, 1000.0, weight_lever_m=0.0, ballast_lever_m=0.5)["required_ballast_kg"], 0.0)

    def test_bad_input_is_refused_in_both_languages(self):
        for kw in ({"friction": 0}, {"base_width_m": -1}, {"weight_lever_m": 2.0}, {"supports_per_line": 0}, {"gamma_w": float("nan")}):
            with self.subTest(kw=kw), self.assertRaises(StructuresError) as ctx:
                self.run_(1000.0, 1.0, 1.0, **kw)
            self.assertTrue(ctx.exception.en and ctx.exception.es)


class Foundations(unittest.TestCase):
    def test_pile_pullout_closed_form_and_the_check(self):
        got = S.pile_pullout(0.2, 2.5, 20000.0, demand_n=10000.0, safety_factor=2.0, pile_weight_n=500.0)
        shaft = math.pi * 0.2 * 2.5 * 20000.0
        self.assertAlmostEqual(got["shaft_capacity_n"], shaft, delta=0.01)
        self.assertAlmostEqual(got["allowable_n"], (shaft + 500.0) / 2.0, delta=0.01)
        self.assertTrue(got["ok"])
        self.assertFalse(S.pile_pullout(0.2, 2.5, 20000.0, demand_n=1e6, safety_factor=2.0)["ok"])

    def test_broms_short_pile_closed_form(self):
        got = S.broms_short_cohesionless(0.2, 2.5, 18000.0, 30.0, 6.0, demand_n=1000.0, safety_factor=2.0)
        kp = math.tan(math.radians(60.0)) ** 2
        self.assertAlmostEqual(got["ultimate_lateral_n"], 0.5 * 18000 * 0.2 * 2.5 ** 3 * kp / (6.0 + 2.5), delta=0.01)
        self.assertIn("short", got["valid_for"])

    def test_footing_pressure_middle_third_and_lift_off(self):
        full = S.footing_pressure(100000.0, 5000.0, 2.0, 2.0, allowable_pa=100000.0)
        self.assertTrue(full["full_contact"])
        self.assertAlmostEqual(full["q_max_pa"], 100000 / 4 * (1 + 6 * 0.05 / 2.0), delta=0.01)
        lifted = S.footing_pressure(100000.0, 60000.0, 2.0, 2.0, allowable_pa=100000.0)
        self.assertFalse(lifted["full_contact"])
        self.assertEqual(lifted["q_min_pa"], 0.0)
        outside = S.footing_pressure(1000.0, 5000.0, 2.0, 2.0, allowable_pa=1e9)
        self.assertEqual((outside["q_max_pa"], outside["ok"], outside["resultant_outside_base"]), (None, False, True))
        json.dumps(outside, allow_nan=False)                   # JSON has no infinity: the stage store refused it in SIM-PV-01C

    def test_bad_input_is_refused(self):
        for call in (lambda: S.pile_pullout(0, 2, 1, demand_n=1, safety_factor=2), lambda: S.broms_short_cohesionless(0.2, 2, 1, 70, 1, demand_n=1, safety_factor=2),
                     lambda: S.footing_pressure(0, 0, 1, 1, allowable_pa=1)):
            with self.assertRaises(StructuresError) as ctx:
                call()
            self.assertTrue(ctx.exception.es)


class Thermal(unittest.TestCase):
    def test_expansion_is_alpha_length_swing(self):
        got = S.expansion(134.0, 50.0, "aluminium")
        self.assertAlmostEqual(got["expansion_mm"], 23e-6 * 134.0 * 50.0 * 1000.0, delta=0.001)
        self.assertEqual(S.joints_needed(got["expansion_mm"], 40.0)["joints"], math.ceil(got["expansion_mm"] / 40.0))
        self.assertEqual(S.joints_needed(0.0, 40.0)["joints"], 0)

    def test_an_unknown_material_is_refused(self):
        with self.assertRaises(StructuresError):
            S.expansion(10, 10, "wood")


class Memorandum(unittest.TestCase):
    def spec(self):
        return json.loads(EXAMPLE.read_text(encoding="utf-8"))

    def test_the_example_gives_a_complete_labelled_document_twice_the_same(self):
        a, b = S.wind_memorandum(self.spec()), S.wind_memorandum(self.spec())
        self.assertEqual(json.dumps(a, sort_keys=True), json.dumps(b, sort_keys=True))
        self.assertEqual((a["document"], a["label"], a["status"]), ("wind_memorandum", "Research-Derived, Pending Verification", "pending review"))
        for key in ("geometry", "wind", "forces", "stability", "foundation", "thermal"):
            self.assertTrue(a["results"][key], key)
        self.assertTrue(a["assumptions"][0]["en"] and a["assumptions"][0]["es"] and a["not_obtained"] and a["warnings"] and a["sources"])
        self.assertIn("net_pressure_coefficients", {n["id"] for n in a["not_obtained"]})

    def test_the_pressure_is_taken_at_the_highest_edge(self):
        spec = self.spec()
        doc = S.wind_memorandum(spec)
        top = S.table_geometry(6.0, 1.5, 134.0, 5.0)["highest_edge_height_m"]
        self.assertAlmostEqual(doc["results"]["wind"]["qp_pa"], S.en_velocity_pressure(30.0, top, "II")["qp_pa"], places=3)

    def test_the_other_method_and_a_missing_datum_are_handled(self):
        spec = self.spec()
        spec["method"], spec["site"] = "asce7", {"basic_wind_speed_ms": 40.0, "exposure": "C"}
        self.assertEqual(S.wind_memorandum(spec)["results"]["wind"]["method"], "asce7")
        for drop in (("coefficients",), ("site", "basic_wind_speed_ms"), ("structure", "friction"), ("table", "tilt_deg")):
            bad = self.spec()
            target = bad
            for key in drop[:-1]:
                target = target[key]
            del target[drop[-1]]
            with self.subTest(drop=drop), self.assertRaises(StructuresError) as ctx:
                S.wind_memorandum(bad)
            self.assertTrue(ctx.exception.en and ctx.exception.es)
        with self.assertRaises(StructuresError):
            S.wind_memorandum([])

    def test_the_summary_says_whether_every_check_passes_and_how_much_ballast_is_asked(self):
        doc = S.wind_memorandum(self.spec())
        self.assertEqual(doc["summary"]["resisted_by"], "foundations")
        self.assertEqual(set(doc["summary"]["checks"]), {"pile_pullout", "lateral"})            # on piles only the foundation checks count
        self.assertEqual(doc["summary"]["all_checks_ok"], all(doc["summary"]["checks"].values()))
        ballast = self.spec()
        ballast["structure"]["resisted_by"] = "weight"
        self.assertIn("uplift", S.wind_memorandum(ballast)["summary"]["checks"])
        heavy = self.spec()
        heavy["structure"]["weight_n"] = 5e6
        self.assertTrue(S.wind_memorandum(heavy)["results"]["stability"]["checks"]["uplift"]["ok"])

    def test_the_lateral_demand_of_a_support_is_the_factored_shear_unless_given(self):
        doc = S.wind_memorandum(self.spec())
        shear = doc["results"]["stability"]["per_support_shear_n"]
        self.assertAlmostEqual(shear, 1.5 * doc["results"]["stability"]["checks"]["sliding"]["demand_n"] / 1.5 / (2 * 28), delta=0.05)
        self.assertEqual(doc["results"]["foundation"]["lateral"]["demand_n"], shear)
        given = self.spec()
        given["foundation"]["lateral"]["demand_n"] = 123.0
        self.assertEqual(S.wind_memorandum(given)["results"]["foundation"]["lateral"]["demand_n"], 123.0)

    def test_a_bad_resisted_by_is_refused(self):
        bad = self.spec()
        bad["structure"]["resisted_by"] = "magic"
        with self.assertRaises(StructuresError):
            S.wind_memorandum(bad)

    def test_a_foundation_that_is_not_given_is_not_checked(self):
        spec = self.spec()
        del spec["foundation"], spec["thermal"]
        doc = S.wind_memorandum(spec)
        self.assertEqual((doc["results"]["foundation"], doc["results"]["thermal"]), ({}, {}))


if __name__ == "__main__":
    unittest.main()
