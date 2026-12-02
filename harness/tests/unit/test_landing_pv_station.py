"""The station and the inverter pad of the landing form (ground plant): optional, advanced, never defaulted by the form beyond its proposal; typed together."""
import sys
import unittest
from pathlib import Path

LANDING = Path(__file__).resolve().parents[2] / "tools" / "landing"
sys.path.insert(0, str(LANDING))
import pv  # noqa: E402

BASE = {"pv.mode": "ground", "pv.latitude_deg": "-34.6", "pv.longitude_deg": "-58.4", "pv.site_width_m": "60", "pv.site_length_m": "40"}
NAMES = ("station_width_m", "station_depth_m", "pad_width_m", "pad_depth_m")


def answers(**extra):
    return dict(BASE, **{f"pv.{k}": v for k, v in extra.items()})


class StationFields(unittest.TestCase):
    def test_the_fields_are_in_the_form_optional_and_advanced_without_a_value(self):
        fields = {f["path"]: f for f in pv.form()["fields"]}
        for name in NAMES:
            self.assertIn(f"pv.{name}", fields, name)
            self.assertFalse(fields[f"pv.{name}"]["required"], name)
            self.assertTrue(fields[f"pv.{name}"]["advanced"], name)
            self.assertNotIn("value", fields[f"pv.{name}"], name)

    def test_without_answers_the_layout_keeps_the_proposal_of_the_form(self):
        lay = pv.section(answers())["layout"]
        self.assertEqual(lay["station"], pv.DEFAULTS["layout"]["station"])
        self.assertEqual(lay["inverter_pad"], pv.DEFAULTS["layout"]["inverter_pad"])
        self.assertIsNone(pv.check(answers()))

    def test_typed_values_replace_the_proposal(self):
        lay = pv.section(answers(station_width_m="1", station_depth_m="1", pad_width_m="0.8", pad_depth_m="0.5"))["layout"]
        self.assertEqual((lay["station"], lay["inverter_pad"]), ({"width_m": 1.0, "depth_m": 1.0}, {"width_m": 0.8, "depth_m": 0.5}))
        only = pv.section(answers(station_width_m="1", station_depth_m="1"))["layout"]
        self.assertEqual(only["inverter_pad"], pv.DEFAULTS["layout"]["inverter_pad"])

    def test_a_width_and_a_depth_are_asked_together_and_must_be_in_range(self):
        self.assertEqual(pv.check(answers(station_width_m="1"))["code"], "pv_missing")
        self.assertEqual(pv.check(answers(pad_depth_m="0.4"))["code"], "pv_missing")
        self.assertEqual(pv.check(answers(station_width_m="0", station_depth_m="1"))["code"], "pv_range")

    def test_every_label_exists_in_both_languages(self):
        html = (LANDING / "index.html").read_text(encoding="utf-8")
        for name in NAMES:
            self.assertEqual(html.count(f'"pv.{name}":'), 2, name)


if __name__ == "__main__":
    unittest.main()
