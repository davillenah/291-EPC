"""PV-14: shading of roof modules by obstacles. Geometry checks (no norm value): no height means not evaluated, a tall obstacle on the sunny side shades more than a low one or one on the far side."""
import unittest

from epc_pv import PvError, obstacle_shading

LAT, LON = -34.6, -58.4                                  # Buenos Aires


def plane(obstacles):
    cells = [{"x": 0.5 + 1.1 * c, "y": 3.0 + 1.7 * r} for r in range(2) for c in range(6)]
    return {"id": "R1", "tilt_deg": 20.0, "azimuth_deg": 0.0, "module": {"width_m": 1.0, "depth_m": 1.6}, "cells": cells, "obstacles": obstacles}


def box(y, h):
    return {"x": 2.0, "y": y, "width_m": 1.0, "depth_m": 1.0, "height_m": h}


class Shading(unittest.TestCase):
    def test_no_obstacle_means_no_loss(self):
        got = obstacle_shading(plane([]), LAT, LON)
        self.assertEqual((got["beam_loss_pct"], got["evaluated"]), (0.0, 0))

    def test_an_obstacle_without_height_is_listed_and_never_defaulted(self):
        ob = box(1.0, 1.0)
        ob.pop("height_m")
        got = obstacle_shading(plane([ob]), LAT, LON)
        self.assertEqual((got["beam_loss_pct"], got["evaluated"], got["not_evaluated"]), (0.0, 0, ["R1.obstacles[0]"]))
        self.assertTrue(got["warnings"][0]["en"] and got["warnings"][0]["es"])

    def test_a_taller_obstacle_shades_more(self):
        low, high = (obstacle_shading(plane([box(1.0, h)]), LAT, LON)["beam_loss_pct"] for h in (1.0, 3.0))
        self.assertGreater(high, low)
        self.assertGreater(low, 0.0)  # 1 m reaches the modules in winter

    def test_the_equator_side_obstacle_shades_more_than_the_far_side(self):
        # the plane faces north (the sunny side in the southern hemisphere): an obstacle at the eave (y = 1) casts its shadow up the slope onto the modules (y 3 to 6.4); one above them (y = 8) casts it away
        sunny, far = (obstacle_shading(plane([box(y, 1.5)]), LAT, LON)["beam_loss_pct"] for y in (1.0, 8.0))
        self.assertGreater(sunny, far)

    def test_the_result_is_deterministic_and_labelled(self):
        a, b = (obstacle_shading(plane([box(1.0, 1.0)]), LAT, LON) for _ in range(2))
        self.assertEqual(a, b)
        self.assertEqual((a["label"], a["status"]), ("Research-Derived, Pending Verification", "pending review"))
        self.assertTrue(a["diffuse_not_shaded"])
        self.assertTrue(all(0.0 <= m["loss_pct"] <= 100.0 for m in a["modules"]))

    def test_bad_input_is_refused_in_both_languages(self):
        bad = plane([])
        bad["module"] = {"width_m": 0, "depth_m": 1.6}
        with self.assertRaises(PvError) as ctx:
            obstacle_shading(bad, LAT, LON)
        self.assertTrue(ctx.exception.en and ctx.exception.es)


class Defensive(unittest.TestCase):
    def test_fewer_than_three_points_have_no_hull_and_a_sun_behind_the_plane_gives_no_shadow(self):
        from epc_pv import shading
        self.assertEqual(shading._hull([(0.0, 0.0), (1.0, 1.0)]), [(0.0, 0.0), (1.0, 1.0)])
        ex, ey, normal = shading._frame(20.0, 0.0)
        behind = (-normal[0], -normal[1], -normal[2])
        self.assertEqual(shading._shadow(box(1.0, 1.0), behind, ex, ey, normal), [])


if __name__ == "__main__":
    unittest.main()


class ArrayShadingLoss(unittest.TestCase):
    """PV-31 engine side: an array may carry `shading_loss_pct`; the larger of it and the typical shading loss applies."""

    def energy(self, **array):
        import test_pv as P
        from epc_pv import run
        return run(P.doc(**array)).arrays[0]["ac_kwh"]

    def test_a_larger_loss_lowers_the_energy_and_a_smaller_one_changes_nothing(self):
        base = self.energy()
        self.assertEqual(self.energy(shading_loss_pct=1.0), base)
        self.assertLess(self.energy(shading_loss_pct=20.0), base)

    def test_a_bad_value_is_refused(self):
        import test_pv as P
        from epc_pv import run
        for bad in (-1, 101, "x", True):
            with self.assertRaises(PvError):
                run(P.doc(shading_loss_pct=bad))
