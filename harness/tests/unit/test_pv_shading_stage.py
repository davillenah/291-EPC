"""PV-31: obstacles with `height_m` on a roof plane give the arrays a shading loss; without a height nothing changes (Research-Derived, Pending Verification)."""
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_pv_stage as T  # noqa: E402
from disciplines.electrical_lv.pipeline import STAGES  # noqa: E402


def stage(obstacle):
    document = T.PV.doc()
    template = {k: document["arrays"][0][k] for k in ("module", "inverter", "dc_ac_ratio")}
    document["arrays"] = []
    plane = {"id": "R1", "width_m": 12.0, "slope_m": 12.0, "setback_m": 0.5, "tilt_deg": 20.0, "azimuth_deg": 0.0}
    if obstacle is not None:
        plane["obstacles"] = [obstacle]
    roof = {"planes": [plane], "module_dimensions_mm": [2278, 1134], "module_gap_m": 0.02, "array": template, "target_modules": 6}
    return STAGES[2].run(T.ctx_with({"document": document, "roof": roof}))


class Obstacles(unittest.TestCase):
    def test_a_tall_obstacle_in_front_of_the_modules_adds_a_shading_loss(self):
        res = stage({"x": 0.5, "y": 0.5, "width_m": 1.0, "depth_m": 1.0, "height_m": 3.0})
        self.assertEqual(res.status, "ok")
        pv = res.outputs["pv"]
        self.assertGreater(pv["roof"]["shading"]["R1"]["beam_loss_pct"], 0.0)
        self.assertEqual(pv["roof"]["shading"]["R1"]["label"], "Research-Derived, Pending Verification")
        json.dumps(res.to_dict())

    def test_without_a_height_there_is_no_shading_section_and_the_energy_is_unchanged(self):
        base = stage(None).outputs["pv"]
        flat = stage({"x": 0.5, "y": 0.5, "width_m": 1.0, "depth_m": 1.0}).outputs["pv"]
        self.assertNotIn("shading", flat["roof"])
        self.assertEqual(base["arrays"][0]["ac_kwh"], flat["arrays"][0]["ac_kwh"])

    def test_the_shaded_plant_yields_less(self):
        base = stage(None).outputs["pv"]["arrays"][0]["ac_kwh"]
        shaded = stage({"x": 0.5, "y": 0.5, "width_m": 6.0, "depth_m": 1.0, "height_m": 6.0}).outputs["pv"]["arrays"][0]["ac_kwh"]
        self.assertLessEqual(shaded, base)


if __name__ == "__main__":
    unittest.main()
