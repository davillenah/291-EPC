"""The wind and structure answers of the landing form (WND-05, STR-02): optional, advanced, never defaulted; they become `engine_inputs.pv.structure` and the lowest edge of the layout."""
import sys
import unittest
from pathlib import Path

LANDING = Path(__file__).resolve().parents[2] / "tools" / "landing"
sys.path.insert(0, str(LANDING))
import pv  # noqa: E402
import pv_structure_form as PSF  # noqa: E402

BASE = {"pv.mode": "ground", "pv.latitude_deg": "-34.6", "pv.longitude_deg": "-58.4", "pv.site_width_m": "60", "pv.site_length_m": "40"}
CORE = {"pv.wind_method": "asce7", "pv.wind_exposure": "C", "pv.wind_speed_ms": "45", "pv.wind_cp_pressure": "1.0", "pv.wind_cp_suction": "1.0", "pv.struct_weight_kg": "1991.6", "pv.struct_base_width_m": "1",
        "pv.struct_weight_lever_m": "0.5", "pv.struct_friction": "0.3", "pv.struct_gamma_g": "0.9", "pv.struct_gamma_w": "1.5", "pv.front_clearance_m": "6"}
PILE = {"pv.pile_diameter_m": "0.2", "pv.pile_length_m": "2.5", "pv.pile_skin_friction_pa": "20000", "pv.pile_safety_factor": "2"}

LATERAL = {"pv.lateral_diameter_m": "0.2", "pv.lateral_length_m": "2.5", "pv.lateral_unit_weight_n_m3": "18000", "pv.lateral_friction_angle_deg": "30", "pv.lateral_load_height_m": "6", "pv.lateral_safety_factor": "2"}


def answers(*parts, **extra):
    out = dict(BASE)
    for p in parts:
        out.update(p)
    out.update(extra)
    return out


class StructureFields(unittest.TestCase):
    def test_the_fields_are_in_the_form_optional_advanced_and_without_a_default(self):
        fields = {f["path"]: f for f in pv.form()["fields"]}
        for name in PSF.FIELDS:
            self.assertIn(f"pv.{name}", fields, name)
            self.assertFalse(fields[f"pv.{name}"]["required"], name)
            self.assertTrue(fields[f"pv.{name}"]["advanced"], name)
            self.assertNotIn("value", fields[f"pv.{name}"], name)

    def test_without_answers_there_is_no_structure_section(self):
        section = pv.section(answers())
        self.assertNotIn("structure", section)
        self.assertEqual(section["layout"].get("front_clearance_m"), pv.DEFAULTS["layout"].get("front_clearance_m"))      # the form changes nothing it was not asked
        self.assertIsNone(pv.check(answers()))

    def test_the_answers_become_the_section_the_stage_reads(self):
        self.assertIsNone(pv.check(answers(CORE)))
        section = pv.section(answers(CORE))
        self.assertEqual(section["structure"]["method"], "asce7")
        self.assertEqual(section["structure"]["site"], {"basic_wind_speed_ms": 45.0, "exposure": "C"})
        self.assertEqual(section["structure"]["structure"]["weight_n"], round(1991.6 * 9.80665, 1))
        self.assertEqual(section["structure"]["coefficients"], {"cp_net_pressure": 1.0, "cp_net_suction": 1.0})
        self.assertEqual(section["layout"]["front_clearance_m"], 6.0)
        self.assertNotIn("foundation", section["structure"])

    def test_the_en_method_takes_the_terrain_and_the_pile_goes_with_its_four_data(self):
        en = dict(CORE, **{"pv.wind_method": "en1991-1-4", "pv.wind_terrain": "II"})
        en.pop("pv.wind_exposure")
        section = pv.section(answers(en, PILE))
        self.assertEqual(section["structure"]["site"], {"basic_wind_speed_ms": 45.0, "terrain": "II"})
        self.assertEqual(section["structure"]["foundation"]["pile"]["length_m"], 2.5)

    def test_the_dead_load_and_the_sensitivity_answers_travel_with_the_structure(self):
        extra = {"pv.module_mass_kg": "38.3", "pv.struct_racking_kg": "500", "pv.wind_cp_sensitivity": "0.5, 1; 1.5, 2"}
        self.assertIsNone(pv.check(answers(CORE, extra)))
        out = pv.section(answers(CORE, extra))["structure"]
        self.assertEqual((out["module_mass_kg"], out["racking_kg"], out["cp_sensitivity"]), (38.3, 500.0, [0.5, 1.0, 1.5, 2.0]))
        self.assertNotIn("module_mass_kg", pv.section(answers(CORE))["structure"])
        self.assertEqual(pv.check(answers(CORE, {"pv.wind_cp_sensitivity": "0.5, x"}))["code"], "pv_number")
        self.assertEqual(pv.check(answers(CORE, {"pv.wind_cp_sensitivity": "0, 1"}))["code"], "pv_number")
        self.assertEqual(pv.check(answers({"pv.module_mass_kg": "38.3"}))["code"], "pv_missing")        # no wind and structure answers to hang it on

    def test_the_laterally_loaded_pile_joins_the_foundation_and_is_asked_whole(self):
        both = pv.section(answers(CORE, PILE, LATERAL))["structure"]["foundation"]
        self.assertEqual(set(both), {"pile", "lateral"})
        self.assertEqual(both["lateral"]["friction_angle_deg"], 30.0)
        self.assertEqual(set(pv.section(answers(CORE, LATERAL))["structure"]["foundation"]), {"lateral"})
        part = {k: v for k, v in LATERAL.items() if k != "pv.lateral_load_height_m"}
        self.assertEqual(pv.check(answers(CORE, part))["code"], "pv_missing")

    def test_what_is_missing_is_asked_not_filled(self):
        for name in ("pv.wind_speed_ms", "pv.struct_friction", "pv.front_clearance_m", "pv.wind_exposure"):
            part = {k: v for k, v in CORE.items() if k != name}
            self.assertEqual(pv.check(answers(part))["code"], "pv_missing", name)
        self.assertEqual(pv.check(answers(CORE, {"pv.pile_diameter_m": "0.2"}))["code"], "pv_missing")
        self.assertEqual(pv.check(answers(PILE))["code"], "pv_missing")

    def test_a_choice_outside_its_options_and_a_value_out_of_range_are_refused(self):
        self.assertEqual(pv.check(answers(CORE, {"pv.wind_method": "other"}))["code"], "pv_range")
        self.assertEqual(pv.check(answers(CORE, {"pv.wind_exposure": "Z"}))["code"], "pv_range")
        self.assertEqual(pv.check(answers(CORE, {"pv.wind_speed_ms": "0"}))["code"], "pv_range")
        self.assertEqual(pv.check(answers(CORE, {"pv.struct_resisted_by": "magic"}))["code"], "pv_range")

    def test_a_roof_plant_does_not_take_them(self):
        roof = dict(answers(CORE), **{"pv.mode": "rooftop", "pv.roof_width_m": "12", "pv.roof_slope_m": "6"})
        self.assertEqual(pv.check(roof)["code"], "pv_range")

    def test_the_stage_runs_what_the_form_builds(self):
        from disciplines.electrical_lv.stages import pv_structure
        section = pv.section(answers(CORE, PILE))
        self.assertEqual(pv_structure.check(section["structure"], "structure"), [])

    def test_every_label_exists_in_both_languages(self):
        html = (LANDING / "index.html").read_text(encoding="utf-8")
        for name in PSF.FIELDS:
            self.assertEqual(html.count(f'"pv.{name}":'), 2, name)
        for option in ("en1991-1-4", "asce7", "weight", "foundations") + PSF.TERRAINS + PSF.EXPOSURES:
            self.assertEqual(html.count(f'"{option}":') + html.count(f",{option}:") + html.count(f"{{{option}:"), 2, option)


if __name__ == "__main__":
    unittest.main()
