"""The DC side answers of the landing form (PV-15 to PV-23): optional, advanced, never defaulted; each one becomes the `engine_inputs.pv` section the stage reads."""
import sys
import unittest
from pathlib import Path

LANDING = Path(__file__).resolve().parents[2] / "tools" / "landing"
sys.path.insert(0, str(LANDING))
import pv  # noqa: E402

BASE = {"pv.mode": "ground", "pv.latitude_deg": "-34.6", "pv.longitude_deg": "-58.4", "pv.site_width_m": "60", "pv.site_length_m": "40"}
CABLE = {"pv.dc_cable_length_m": "35.75", "pv.dc_cable_ambient_c": "34.67", "pv.dc_cable_installation": "single_on_surface"}


def answers(**extra):
    return dict(BASE, **extra)


class DcFields(unittest.TestCase):
    def test_the_fields_are_in_the_form_optional_and_advanced(self):
        fields = {f["path"]: f for f in pv.form()["fields"]}
        for name in pv.DC_FIELDS:
            self.assertIn(f"pv.{name}", fields, name)
            self.assertFalse(fields[f"pv.{name}"]["required"], name)
            self.assertTrue(fields[f"pv.{name}"]["advanced"], name)
            self.assertNotIn("value", fields[f"pv.{name}"], f"{name} has no default")

    def test_without_answers_the_section_has_none_of_them(self):
        section = pv.section(answers())
        for key in ("dc_cables", "dc_protection", "earthing", "om"):
            self.assertNotIn(key, section)
        self.assertIsNone(pv.check(answers()))

    def test_the_cable_becomes_the_stage_section(self):
        self.assertIsNone(pv.check(answers(**CABLE)))
        self.assertEqual(pv.section(answers(**CABLE))["dc_cables"], {"length_m": 35.75, "ambient_c": 34.67, "installation": "single_on_surface"})
        self.assertEqual(pv.section(answers(**CABLE, **{"pv.dc_cable_max_drop_pct": "1"}))["dc_cables"]["max_drop_pct"], 1.0)

    def test_the_cable_needs_its_three_data_together(self):
        for drop in CABLE:
            partial = {k: v for k, v in CABLE.items() if k != drop}
            self.assertEqual(pv.check(answers(**partial))["code"], "pv_missing", drop)
        self.assertEqual(pv.check(answers(**{"pv.dc_cable_max_drop_pct": "1"}))["code"], "pv_missing")

    def test_a_choice_outside_its_options_and_a_bad_number_are_refused(self):
        self.assertEqual(pv.check(answers(**dict(CABLE, **{"pv.dc_cable_installation": "buried"})))["code"], "pv_range")
        self.assertEqual(pv.check(answers(**{"pv.earthing_material": "gold"}))["code"], "pv_range")
        self.assertEqual(pv.check(answers(**{"pv.fuse_ratings_a": "10, x"}))["code"], "pv_number")
        self.assertEqual(pv.check(answers(**dict(CABLE, **{"pv.dc_cable_length_m": "0"})))["code"], "pv_range")

    def test_fuse_earthing_and_om(self):
        sec = pv.section(answers(**{"pv.fuse_module_max_a": "20", "pv.fuse_ratings_a": "10, 15; 16", "pv.earthing_material": "copper", "pv.earthing_lightning": "yes", "pv.om_plan": "yes"}))
        self.assertEqual(sec["dc_protection"], {"module_max_series_fuse_a": 20.0, "fuse_ratings_a": [10.0, 15.0, 16.0]})
        self.assertEqual(sec["earthing"], {"material": "copper", "lightning_protection": True})
        self.assertEqual(sec["om"], {})
        self.assertNotIn("om", pv.section(answers(**{"pv.om_plan": "no"})))

    def test_the_stage_accepts_what_the_form_builds(self):
        from disciplines.electrical_lv.stages import pv_dc_cables, pv_dc_protection, pv_earthing, pv_om
        sec = pv.section(answers(**CABLE, **{"pv.fuse_module_max_a": "20", "pv.earthing_material": "steel", "pv.om_plan": "yes"}))
        self.assertEqual(pv_dc_cables.check(sec["dc_cables"]), [])
        self.assertEqual(pv_dc_protection.check(sec["dc_protection"]), [])
        self.assertEqual(pv_earthing.check(sec["earthing"]), [])
        self.assertEqual(pv_om.check(sec["om"]), [])

    def test_every_label_exists_in_both_languages(self):
        html = (LANDING / "index.html").read_text(encoding="utf-8")
        for name in pv.DC_FIELDS:
            self.assertEqual(html.count(f'"pv.{name}":'), 2, name)
        for option in pv.DC_INSTALLATIONS + pv.EARTHING_MATERIALS + pv.YES_NO:
            self.assertEqual(html.count(f",{option}:\"") + html.count(f"{{{option}:\""), 2, option)


if __name__ == "__main__":
    unittest.main()
