"""The fire detection engine (research-derived, pending verification): each calculation against an independent closed form or a geometric check, the refusals in both languages and the memorandum."""
import json
import math
import unittest
from pathlib import Path

import epc_fire_detection as F
from epc_fire_detection import FireDetectionError

EXAMPLE = Path(__file__).resolve().parents[1] / "examples" / "office_floor.json"


class Layout(unittest.TestCase):
    def test_a_room_that_one_detector_covers_gets_one(self):
        got = F.room_grid(5.0, 4.0, 7.5)
        self.assertEqual((got["count"], got["nx"], got["ny"]), (1, 1, 1))
        self.assertAlmostEqual(got["max_distance_m"], math.hypot(2.5, 2.0), places=3)
        self.assertEqual(got["positions"], [[2.5, 2.0]])

    def test_every_point_of_the_room_is_inside_the_radius_and_the_cell_area_respects_the_limit(self):
        for length, width, radius, area in ((24.0, 12.0, 7.5, None), (30.0, 9.0, 6.37, 82.81), (11.0, 11.0, 5.3, None), (60.0, 3.0, 7.5, 112.0)):
            got = F.room_grid(length, width, radius, area)
            self.assertLessEqual(got["max_distance_m"], radius + 1e-6)
            self.assertLessEqual(F.max_distance_to_detector(got["positions"], length, width, step_m=0.5), radius + 0.36)          # the sampled check, to the sampling step
            if area:
                self.assertLessEqual(got["cell_area_m2"], area + 1e-6)
            self.assertEqual(got["count"], got["nx"] * got["ny"])

    def test_the_grid_is_the_smallest_one(self):
        got = F.room_grid(24.0, 12.0, 7.5)
        for nx in range(1, got["nx"] + 1):
            for ny in range(1, got["ny"] + 1):
                if nx * ny < got["count"]:
                    self.assertGreater(math.hypot(24.0 / nx / 2, 12.0 / ny / 2), 7.5)

    def test_a_smaller_radius_never_needs_fewer_detectors(self):
        self.assertGreaterEqual(F.room_grid(24.0, 12.0, 5.3)["count"], F.room_grid(24.0, 12.0, 7.5)["count"])

    def test_bad_input_is_refused_in_both_languages(self):
        for args in ((0, 5, 5), (5, -1, 5), (5, 5, 0), (float("nan"), 5, 5)):
            with self.assertRaises(FireDetectionError) as ctx:
                F.room_grid(*args)
            self.assertTrue(ctx.exception.en and ctx.exception.es)


class Coverage(unittest.TestCase):
    def test_nfpa_smoke_is_the_factor_times_the_spacing(self):
        r = F.coverage_rule("nfpa72", "smoke")
        self.assertAlmostEqual(r["radius_m"], 0.7 * 9.1, places=3)
        self.assertAlmostEqual(r["area_m2"], 9.1 ** 2, places=3)
        self.assertEqual((r["label"], r["status"]), ("Research-Derived, Pending Verification", "pending review"))

    def test_bs_values_and_the_heat_height_limit(self):
        self.assertEqual(F.coverage_rule("bs5839_1", "smoke")["radius_m"], 7.5)
        heat = F.coverage_rule("bs5839_1", "heat", 8.0, heat_class="A1")
        self.assertEqual((heat["radius_m"], heat["max_ceiling_height_m"], heat["height_ok"]), (5.3, 9.0, True))
        self.assertFalse(F.coverage_rule("bs5839_1", "heat", 8.5, heat_class="other")["height_ok"])

    def test_what_was_not_obtained_is_refused_with_a_reason_and_an_override_is_accepted(self):
        with self.assertRaises(FireDetectionError) as ctx:
            F.coverage_rule("nfpa72", "heat")
        self.assertIn("coverage", ctx.exception.en)
        over = F.coverage_rule("nfpa72", "heat", override={"radius_m": 7.0, "area_m2": 70.0})
        self.assertEqual((over["radius_m"], over["area_m2"], over["source"]), (7.0, 70.0, "override"))
        for bad in (("iso", "smoke"), ("nfpa72", "flame")):
            with self.assertRaises(FireDetectionError):
                F.coverage_rule(*bad)


class Power(unittest.TestCase):
    def test_battery_is_standby_plus_alarm_times_the_factor(self):
        got = F.battery_capacity_ah(0.35, 24.0, 1.8, 0.5, 1.25)
        self.assertAlmostEqual(got["capacity_ah"], (0.35 * 24 + 1.8 * 0.5) * 1.25, places=4)
        self.assertAlmostEqual(got["standby_ah"], 8.4)
        with self.assertRaises(FireDetectionError):
            F.battery_capacity_ah(0.35, 24.0, 1.8, 0.5, 0.9)

    def test_voltage_drop_and_the_length_it_allows(self):
        got = F.voltage_drop(0.6, 120.0, 1.5, supply_v=24.0, max_drop_pct=25.0)
        self.assertAlmostEqual(got["drop_v"], 0.6 * 0.0175 * 2 * 120 / 1.5, places=3)
        self.assertAlmostEqual(got["end_voltage_v"], 24.0 - got["drop_v"], places=3)
        length = F.max_length_m(0.6, 1.5, supply_v=24.0, max_drop_pct=25.0)
        edge = F.voltage_drop(0.6, length, 1.5, supply_v=24.0, max_drop_pct=25.0)
        self.assertAlmostEqual(edge["drop_pct"], 25.0, places=2)
        self.assertFalse(F.voltage_drop(0.6, length * 1.1, 1.5, supply_v=24.0, max_drop_pct=25.0)["ok"])

    def test_loop_limits_are_the_manufacturers(self):
        ok = F.loop_check(100, 1500.0, 40.0, max_devices=159, max_length_m_=2000.0, max_resistance_ohm=50.0)
        self.assertTrue(ok["ok"])
        bad = F.loop_check(200, 1500.0, 40.0, max_devices=159, max_length_m_=2000.0, max_resistance_ohm=50.0)
        self.assertEqual([k for k, c in bad["checks"].items() if not c["ok"]], ["devices"])


class Audibility(unittest.TestCase):
    def test_six_dB_per_doubling_and_the_inverse(self):
        self.assertAlmostEqual(F.level_at_distance(100.0, 2.0) - F.level_at_distance(100.0, 4.0), 20 * math.log10(2), places=2)
        self.assertEqual(F.level_at_distance(100.0, 1.0), 100.0)
        d = F.distance_for_level(100.0, 70.0)
        self.assertAlmostEqual(F.level_at_distance(100.0, d), 70.0, places=2)
        self.assertEqual(F.distance_for_level(60.0, 70.0), 0.0)
        self.assertLess(F.distance_for_level(100.0, 70.0, extra_attenuation_db=10.0), d)

    def test_the_required_level_is_the_ambient_plus_the_margin_but_not_below_the_minimum(self):
        self.assertEqual(F.required_level_db(50.0, 15.0, 75.0), 75.0)
        self.assertEqual(F.required_level_db(70.0, 15.0, 75.0), 85.0)
        self.assertEqual(F.required_level_db(50.0, 5.0), 55.0)

    def test_the_check_reports_the_margin_and_the_reach(self):
        got = F.audibility_check(100.0, 18.0, 65.0)
        self.assertEqual(got["ok"], got["level_db"] >= 65.0)
        self.assertAlmostEqual(got["margin_db"], got["level_db"] - 65.0, places=3)
        self.assertGreaterEqual(got["max_distance_m"], 18.0 if got["ok"] else 0.0)


class Zoning(unittest.TestCase):
    def test_areas_add_up_per_zone_and_are_checked_against_the_limit_given(self):
        rooms = [{"zone": "A", "length_m": 10, "width_m": 10}, {"zone": "A", "length_m": 5, "width_m": 5}, {"zone": "B", "length_m": 50, "width_m": 50}]
        areas = F.zone_areas(rooms)
        self.assertEqual(areas, {"A": 125.0, "B": 2500.0})
        got = F.zone_check(areas, 2000.0)
        self.assertEqual((got["zones"]["A"]["ok"], got["zones"]["B"]["ok"], got["ok"]), (True, False, False))


class Memorandum(unittest.TestCase):
    def spec(self):
        return json.loads(EXAMPLE.read_text(encoding="utf-8"))

    def test_the_example_gives_a_complete_labelled_document_twice_the_same(self):
        a, b = F.fire_detection_memorandum(self.spec()), F.fire_detection_memorandum(self.spec())
        self.assertEqual(json.dumps(a, sort_keys=True), json.dumps(b, sort_keys=True))
        json.dumps(a, allow_nan=False)
        self.assertEqual((a["document"], a["label"], a["status"]), ("fire_detection_memorandum", "Research-Derived, Pending Verification", "pending review"))
        self.assertTrue(a["assumptions"][0]["en"] and a["assumptions"][0]["es"] and a["not_obtained"] and a["warnings"] and a["sources"])
        self.assertIn("loop_limits", {n["id"] for n in a["not_obtained"]})

    def test_totals_and_height_limits_follow_the_rooms(self):
        doc = F.fire_detection_memorandum(self.spec())
        rooms = doc["results"]["rooms"]
        self.assertEqual(doc["results"]["totals"]["detectors"], sum(r["layout"]["count"] for r in rooms))
        self.assertEqual(doc["results"]["totals"]["rooms_over_height_limit"], ["R4"])            # 8.5 m under a class "other" heat detector (limit 7.5 m)
        self.assertFalse(doc["summary"]["checks"]["ceiling_heights"])
        self.assertFalse(doc["summary"]["all_checks_ok"])
        self.assertEqual(doc["results"]["battery"]["capacity_ah"], round((0.35 * 24 + 1.8 * 0.5) * 1.25, 4))

    def test_without_the_optional_parts_only_the_rooms_are_calculated(self):
        spec = self.spec()
        for k in ("zones", "power", "notification", "audibility"):
            spec.pop(k)
        spec["rooms"] = spec["rooms"][:2]
        doc = F.fire_detection_memorandum(spec)
        self.assertEqual((doc["results"]["battery"], doc["results"]["notification"], doc["results"]["audibility"], doc["results"]["zones"]), ({}, {}, {}, {}))
        self.assertTrue(doc["summary"]["all_checks_ok"])

    def test_missing_data_are_refused_in_both_languages(self):
        for edit in (lambda s: s.pop("rooms"), lambda s: s.pop("standard"), lambda s: s["rooms"][0].pop("detector"), lambda s: s["rooms"][0].pop("length_m"), lambda s: s["power"].pop("ageing_factor"),
                     lambda s: s["notification"].pop("panel_voltage_v"), lambda s: s["audibility"].pop("level_at_1m_db"), lambda s: s.update(rooms=[]), lambda s: s["rooms"][0].update(detector="flame")):
            bad = self.spec()
            edit(bad)
            with self.assertRaises(FireDetectionError) as ctx:
                F.fire_detection_memorandum(bad)
            self.assertTrue(ctx.exception.en and ctx.exception.es)
        with self.assertRaises(FireDetectionError):
            F.fire_detection_memorandum([])

    def test_nfpa_heat_without_an_override_is_refused_and_with_one_is_laid_out(self):
        spec = self.spec()
        spec["standard"] = "nfpa72"
        with self.assertRaises(FireDetectionError):
            F.fire_detection_memorandum(spec)
        for r in spec["rooms"]:
            if r["detector"] == "heat":
                r["coverage"] = {"radius_m": 7.0, "area_m2": 70.0}
        self.assertEqual(F.fire_detection_memorandum(spec)["results"]["rooms"][0]["coverage"]["area_m2"], round(9.1 ** 2, 4))


if __name__ == "__main__":
    unittest.main()
