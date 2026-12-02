"""The lightning engine (research-derived, pending verification): each formula against an independent closed form, the geometry of the rolling sphere, the refusals in both languages and the memorandum."""
import json
import math
import unittest
from pathlib import Path

import epc_lightning as L
from epc_lightning import LightningError

EXAMPLE = Path(__file__).resolve().parents[1] / "examples" / "lightning_structure.json"


class Exposure(unittest.TestCase):
    def test_ground_flash_density_and_collection_area_follow_the_closed_forms(self):
        self.assertAlmostEqual(L.ground_flash_density(30.0)["ng_per_km2_year"], 0.04 * 30 ** 1.25, places=3)
        a = L.collection_area(134.0, 1.5, 7.5)["collection_area_m2"]
        h3 = 3 * 7.5
        self.assertAlmostEqual(a, 134 * 1.5 + 2 * h3 * (134 + 1.5) + math.pi * h3 ** 2, delta=0.01)

    def test_dangerous_events_use_the_location_factor(self):
        iso, hill = L.dangerous_events(2.0, 10000.0, "isolated"), L.dangerous_events(2.0, 10000.0, "isolated_on_hilltop")
        self.assertAlmostEqual(iso["nd_per_year"], 2.0 * 10000.0 * 1.0 * 1e-6, places=9)
        self.assertAlmostEqual(hill["nd_per_year"] / iso["nd_per_year"], 2.0, places=6)

    def test_risk_is_the_sum_of_n_p_l_and_is_compared_with_the_tolerable_risk(self):
        got = L.risk_components(0.1, [{"name": "a", "probability": 0.5, "loss": 0.1}, {"name": "b", "probability": 0.2, "loss": 0.5}])
        self.assertAlmostEqual(got["total_risk"], 0.1 * 0.05 + 0.1 * 0.1, places=9)
        self.assertTrue(got["protection_needed"])
        self.assertFalse(L.risk_components(1e-6, [{"name": "a", "probability": 0.01, "loss": 0.01}])["protection_needed"])

    def test_bad_probabilities_are_refused(self):
        for comp in ({"probability": 1.5, "loss": 0.1}, {"probability": -1, "loss": 0.1}, {"probability": "x", "loss": 0.1}, {"loss": 0.1}):
            with self.assertRaises(LightningError) as ctx:
                L.risk_components(0.1, [comp])
            self.assertTrue(ctx.exception.en and ctx.exception.es)


class RollingSphere(unittest.TestCase):
    def test_the_levels_and_the_rod_radius_follow_the_geometry(self):
        self.assertEqual([L.rolling_sphere(x)["rolling_sphere_m"] for x in ("I", "II", "III", "IV")], [20.0, 30.0, 45.0, 60.0])
        r = L.rod_protection_radius(10.0, 0.0, 45.0)["protected_radius_m"]
        self.assertAlmostEqual(r, math.sqrt(10 * (2 * 45 - 10)), places=3)
        mid = L.rod_protection_radius(10.0, 5.0, 45.0)["protected_radius_m"]
        self.assertAlmostEqual(mid, math.sqrt(10 * 80) - math.sqrt(5 * 85), places=3)
        self.assertLess(mid, r)
        self.assertEqual(L.rod_protection_radius(10.0, 11.0, 45.0)["protected_radius_m"], 0.0)

    def test_a_rod_taller_than_the_sphere_and_an_unknown_level_are_refused(self):
        for call in (lambda: L.rod_protection_radius(50.0, 1.0, 45.0), lambda: L.rolling_sphere("V")):
            with self.assertRaises(LightningError) as ctx:
                call()
            self.assertTrue(ctx.exception.es)

    def test_a_taller_rod_protects_more_at_the_same_height(self):
        self.assertLess(L.rod_protection_radius(8.0, 5.0, 45.0)["protected_radius_m"], L.rod_protection_radius(12.0, 5.0, 45.0)["protected_radius_m"])


class EarthingSafety(unittest.TestCase):
    def test_tolerable_voltages_follow_the_closed_forms(self):
        got = L.tolerable_voltages(0.5, 100.0)
        ib = 0.116 / math.sqrt(0.5)
        self.assertAlmostEqual(got["touch_v"], (1000 + 1.5 * 100) * ib, delta=0.01)
        self.assertAlmostEqual(got["step_v"], (1000 + 6 * 100) * ib, delta=0.01)
        self.assertGreater(got["step_v"], got["touch_v"])
        self.assertLess(L.tolerable_voltages(2.0, 100.0)["touch_v"], got["touch_v"])
        self.assertGreater(L.tolerable_voltages(0.5, 100.0, body_weight_kg="70")["touch_v"], got["touch_v"])

    def test_a_clearing_time_outside_the_validity_is_refused(self):
        for t in (0.01, 5.0):
            with self.assertRaises(LightningError):
                L.tolerable_voltages(t, 100.0)

    def test_gpr_and_the_electrodes_needed(self):
        gpr = L.ground_potential_rise(2000.0, 5.0, touch_limit_v=300.0)
        self.assertEqual((gpr["gpr_v"], gpr["screening_ok"], gpr["further_study_needed"]), (10000.0, False, True))
        self.assertTrue(L.ground_potential_rise(10.0, 5.0, touch_limit_v=300.0)["screening_ok"])
        got = L.electrodes_needed(30.0, 10.0, 0.8)
        self.assertEqual(got["electrodes"], math.ceil(30 / (0.8 * 10)))
        self.assertLessEqual(got["resistance_ohm"], 10.0)
        with self.assertRaises(LightningError):
            L.electrodes_needed(30.0, 10.0, 1.2)


class Memorandum(unittest.TestCase):
    def spec(self):
        return json.loads(EXAMPLE.read_text(encoding="utf-8"))

    def test_the_example_gives_a_complete_labelled_document_twice_the_same(self):
        a, b = L.lightning_memorandum(self.spec()), L.lightning_memorandum(self.spec())
        self.assertEqual(json.dumps(a, sort_keys=True), json.dumps(b, sort_keys=True))
        self.assertEqual((a["document"], a["label"], a["status"]), ("lightning_memorandum", "Research-Derived, Pending Verification", "pending review"))
        for key in ("exposure", "protection", "earthing"):
            self.assertTrue(a["results"][key], key)
        self.assertTrue(a["assumptions"][0]["en"] and a["assumptions"][0]["es"] and a["not_obtained"] and a["warnings"] and a["sources"])
        self.assertIn("air_termination_rules_for_pv", {n["id"] for n in a["not_obtained"]})

    def test_the_summary_follows_the_results(self):
        doc = L.lightning_memorandum(self.spec())
        self.assertEqual(doc["summary"]["earthing_screening_ok"], doc["results"]["earthing"]["gpr"]["screening_ok"])
        self.assertEqual(doc["summary"]["electrodes"], doc["results"]["earthing"]["electrodes"]["electrodes"])

    def test_a_given_flash_density_replaces_the_thunderstorm_days_and_parts_are_optional(self):
        spec = self.spec()
        spec["site"] = {"ng_per_km2_year": 3.0}
        for k in ("risk", "protection_level", "rods", "earthing"):
            spec.pop(k)
        doc = L.lightning_memorandum(spec)
        self.assertEqual(doc["results"]["exposure"]["ng_per_km2_year"], 3.0)
        self.assertEqual((doc["results"]["protection"], doc["results"]["earthing"]), ({}, {}))
        self.assertIsNone(doc["summary"]["protection_needed"])

    def test_missing_data_are_refused_in_both_languages(self):
        for drop in (("structure",), ("site",), ("structure", "location"), ("rods", "rod_height_m"), ("earthing", "fault_current_a")):
            bad = self.spec()
            target = bad
            for key in drop[:-1]:
                target = target[key]
            del target[drop[-1]]
            with self.subTest(drop=drop), self.assertRaises(LightningError) as ctx:
                L.lightning_memorandum(bad)
            self.assertTrue(ctx.exception.en and ctx.exception.es)
        with self.assertRaises(LightningError):
            L.lightning_memorandum([])


if __name__ == "__main__":
    unittest.main()
