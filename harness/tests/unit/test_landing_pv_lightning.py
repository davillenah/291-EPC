"""The lightning answers of the landing form (LGT-01): optional, advanced, never defaulted, customer data; they become `engine_inputs.pv.lightning`."""
import sys
import unittest
from pathlib import Path

LANDING = Path(__file__).resolve().parents[2] / "tools" / "landing"
sys.path.insert(0, str(LANDING))
import pv  # noqa: E402
import pv_lightning_form as PLF  # noqa: E402

BASE = {"pv.mode": "ground", "pv.latitude_deg": "-34.6", "pv.longitude_deg": "-58.4", "pv.site_width_m": "60", "pv.site_length_m": "40"}
EXPOSURE = {"pv.lightning_location": "isolated", "pv.lightning_thunderstorm_days": "30"}
RISK = {"pv.lightning_risk_probability": "0.01", "pv.lightning_risk_loss": "0.02"}
ROD = {"pv.lightning_rod_height_m": "10", "pv.lightning_rod_point_height_m": "7.5", "pv.lightning_protection_level": "III"}
EARTH = {"pv.earth_fault_current_a": "2000", "pv.earth_resistance_ohm": "5", "pv.earth_fault_clearing_time_s": "0.5", "pv.earth_surface_resistivity_ohm_m": "100"}
ELECTRODES = {"pv.earth_single_electrode_ohm": "30", "pv.earth_target_ohm": "10", "pv.earth_utilisation_factor": "0.8"}


def answers(*parts):
    out = dict(BASE)
    for p in parts:
        out.update(p)
    return out


class LightningFields(unittest.TestCase):
    def test_the_fields_are_in_the_form_optional_advanced_and_without_a_default(self):
        fields = {f["path"]: f for f in pv.form()["fields"]}
        for name in PLF.FIELDS:
            self.assertIn(f"pv.{name}", fields, name)
            self.assertFalse(fields[f"pv.{name}"]["required"], name)
            self.assertTrue(fields[f"pv.{name}"]["advanced"], name)
            self.assertNotIn("value", fields[f"pv.{name}"], name)

    def test_without_answers_there_is_no_lightning_section(self):
        self.assertNotIn("lightning", pv.section(answers()))
        self.assertIsNone(pv.check(answers()))

    def test_the_exposure_alone_becomes_the_section(self):
        self.assertIsNone(pv.check(answers(EXPOSURE)))
        self.assertEqual(pv.section(answers(EXPOSURE))["lightning"], {"structure": {"location": "isolated"}, "site": {"thunderstorm_days": 30.0}})

    def test_every_group_becomes_its_part_of_the_section(self):
        both = dict(EXPOSURE, **{"pv.lightning_ng_per_km2_year": "2.5"})
        self.assertEqual(pv.section(answers(both))["lightning"]["site"], {"ng_per_km2_year": 2.5})         # the density wins over the days
        sec = pv.section(answers(EXPOSURE, RISK, ROD, EARTH, ELECTRODES, {"pv.lightning_body_weight_kg": "70", "pv.earth_surface_layer_factor_cs": "0.9", "pv.lightning_height_m": "7.5"}))["lightning"]
        self.assertEqual(sec["risk"]["components"][0]["probability"], 0.01)
        self.assertEqual((sec["protection_level"], sec["rods"]), ("III", {"rod_height_m": 10.0, "point_height_m": 7.5}))
        self.assertEqual(sec["earthing"]["surface_layer_factor_cs"], 0.9)
        self.assertEqual(sec["earthing"]["body_weight_kg"], "70")
        self.assertEqual(sec["earthing"]["target_ohm"], 10.0)
        self.assertEqual(sec["structure"]["height_m"], 7.5)

    def test_what_is_missing_is_asked_not_filled(self):
        self.assertEqual(pv.check(answers({"pv.lightning_location": "isolated"}))["code"], "pv_missing")        # no density
        self.assertEqual(pv.check(answers({"pv.lightning_thunderstorm_days": "30"}))["code"], "pv_missing")     # no location
        self.assertEqual(pv.check(answers(EXPOSURE, {"pv.lightning_risk_probability": "0.01"}))["code"], "pv_missing")
        self.assertEqual(pv.check(answers(EXPOSURE, {"pv.lightning_rod_height_m": "10"}))["code"], "pv_missing")
        self.assertEqual(pv.check(answers(EXPOSURE, {k: v for k, v in EARTH.items() if k != "pv.earth_resistance_ohm"}))["code"], "pv_missing")
        self.assertEqual(pv.check(answers(EXPOSURE, ELECTRODES))["code"], "pv_missing")                           # electrodes need the earthing

    def test_a_choice_outside_its_options_and_a_value_out_of_range_are_refused(self):
        self.assertEqual(pv.check(answers(EXPOSURE, {"pv.lightning_location": "moon"}))["code"], "pv_range")
        self.assertEqual(pv.check(answers(EXPOSURE, {"pv.lightning_protection_level": "V"}))["code"], "pv_range")
        self.assertEqual(pv.check(answers(EXPOSURE, {"pv.lightning_risk_probability": "2", "pv.lightning_risk_loss": "0.1"}))["code"], "pv_range")
        self.assertEqual(pv.check(answers(EXPOSURE, {"pv.lightning_body_weight_kg": "60"}))["code"], "pv_range")

    def test_a_roof_plant_does_not_take_them(self):
        roof = dict(answers(EXPOSURE), **{"pv.mode": "rooftop", "pv.roof_width_m": "12", "pv.roof_slope_m": "6"})
        self.assertEqual(pv.check(roof)["code"], "pv_range")

    def test_the_stage_runs_what_the_form_builds(self):
        from disciplines.electrical_lv.stages import pv_structure
        section = pv.section(answers(EXPOSURE, RISK, ROD, EARTH, ELECTRODES))
        self.assertEqual(pv_structure.check(section["lightning"], "lightning"), [])

    def test_every_label_exists_in_both_languages(self):
        html = (LANDING / "index.html").read_text(encoding="utf-8")
        for name in PLF.FIELDS:
            self.assertEqual(html.count(f'"pv.{name}":'), 2, name)
        for option in PLF.LOCATIONS + PLF.BODY_WEIGHTS:
            self.assertEqual(html.count(f',{option}:"') + html.count(f"{{{option}:\""), 2, option)


if __name__ == "__main__":
    unittest.main()
