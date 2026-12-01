"""PV-15: the DC string cable. The values are Research-Derived, Pending Verification (data/dc_cable_reference.json); the tests check the arithmetic and the refusals, not the norm."""
import json
import unittest

import epc_pv
from epc_pv import PvError, config, size_string_cable

reference = epc_pv.dc_cable_reference

STRING = {"isc_a": 11.5, "imp_a": 10.9, "vmp_v": 41.5, "n_series": 20}           # a string of 20 modules: 830 V at the maximum power point
R = {4: 6.0, 6: 4.0, 10: 2.4}                                                    # ohm/km at the conductor temperature, given by the caller


def size(**kw):
    args = dict(string=STRING, length_m=100, ambient_c=40, installation="free_in_air", resistance_ohm_km=R)
    args.update(kw)
    return size_string_cable(args.pop("string"), **args)


class SizeStringCable(unittest.TestCase):
    def test_the_smallest_section_that_carries_the_current_and_keeps_the_drop_is_taken(self):
        got = size()
        self.assertTrue(got["ok"])
        self.assertEqual(got["section_mm2"], 10)                                    # 4 mm2 drops 1.58 % and 6 mm2 1.05 % over 100 m: both above the 1 % of the reference
        self.assertAlmostEqual(got["drop_pct"], 100 * 2 * 100 * 2.4 / 1000 * 10.9 / 830, places=3)
        self.assertAlmostEqual(got["design_current_a"], 1.25 * 11.5, delta=0.01)       # the factor is the `strings.isc_factor` of params.json
        self.assertEqual((got["ampacity_a"], got["ambient_factor"]), (98.0, 1.0))
        self.assertEqual(got["label"], "Research-Derived, Pending Verification")

    def test_the_answer_carries_what_a_memorandum_needs_to_repeat_the_arithmetic(self):
        got = size()
        i = got["inputs"]
        self.assertEqual((i["length_m"], i["ambient_c"], i["isc_a"], i["imp_a"], i["vmp_v"], i["n_series"]), (100.0, 40.0, 11.5, 10.9, 41.5, 20))
        self.assertEqual((got["resistance_ohm_km"], got["conductor_temp_c"], got["ampacity_table_a"]), (2.4, epc_pv.dc_cable_conductor_temp_c(), 98.0))
        again = 100.0 * 2.0 * i["length_m"] * got["resistance_ohm_km"] / 1000.0 * i["imp_a"] / (i["n_series"] * i["vmp_v"])      # the substitution a reader can redo with the returned values
        self.assertEqual(round(again, 3), got["drop_pct"])
        self.assertEqual(got["drop_margin_pct"], round(got["limit_pct"] - again, 3))
        self.assertEqual(got["ampacity_margin_a"], round(got["ampacity_a"] - got["design_current_a"], 1))

    def test_a_shorter_run_takes_a_smaller_section(self):
        self.assertEqual(size(length_m=50)["section_mm2"], 4)
        self.assertEqual(size(length_m=70)["section_mm2"], 6)

    def test_the_ambient_factor_takes_the_column_above_and_never_interpolates(self):
        self.assertEqual([epc_pv.dc_cable_ambient_factor(t) for t in (20, 60, 61, 70, 75, 80, 90)], [1.0, 1.0, 0.92, 0.92, 0.84, 0.84, 0.75])
        self.assertEqual(size(length_m=50, ambient_c=80, installation="touching_on_surface")["ampacity_a"], round(44 * 0.84, 1))

    def test_the_installation_changes_the_ampacity(self):
        self.assertEqual([size(length_m=50, installation=i)["ampacity_a"] for i in ("free_in_air", "single_on_surface", "touching_on_surface")], [55.0, 52.0, 44.0])

    def test_a_string_no_section_of_the_table_serves_is_not_sized_and_says_why_in_both_languages(self):
        far = size(length_m=1000)
        self.assertFalse(far["ok"])
        self.assertIsNone(far["section_mm2"])
        self.assertIn("voltage drop", far["reason"])
        self.assertEqual(far["largest_checked_mm2"], 10)
        self.assertTrue(far["message"]["en"] and far["message"]["es"])
        big = size_string_cable(dict(STRING, isc_a=90.0), length_m=10, ambient_c=40, installation="free_in_air", resistance_ohm_km=R)
        self.assertFalse(big["ok"])
        self.assertIn("ampacity", big["reason"])

    def test_only_the_sections_with_a_value_in_the_table_are_tried(self):
        got = size_string_cable(STRING, length_m=50, ambient_c=40, installation="free_in_air", resistance_ohm_km={4: 6.0, 16: 1.5})
        self.assertEqual(got["section_mm2"], 4)                                    # 16 mm2 has no ampacity in the table: it is never chosen
        self.assertEqual(size_string_cable(STRING, length_m=1000, ambient_c=40, installation="free_in_air", resistance_ohm_km={16: 1.5})["largest_checked_mm2"], None)

    def test_the_limit_and_the_factor_can_be_given(self):
        self.assertEqual(size(length_m=100, max_drop_pct=1.2)["section_mm2"], 6)    # 4 mm2 drops 1.58 %, 6 mm2 1.05 %
        self.assertEqual(size(length_m=100, max_drop_pct=2.0)["section_mm2"], 4)
        self.assertAlmostEqual(size(isc_factor=1.56)["design_current_a"], 1.56 * 11.5, delta=0.01)

    def test_bad_inputs_are_refused_in_both_languages(self):
        for kw in ({"installation": "buried"}, {"ambient_c": 95}, {"length_m": 0}, {"length_m": True}):
            with self.subTest(kw=kw), self.assertRaises(PvError) as ctx:
                size(**kw)
            self.assertTrue(ctx.exception.en and ctx.exception.es)


class TheTableAndTheTemperature(unittest.TestCase):
    def test_the_sections_are_the_ones_with_an_ampacity_and_an_unknown_installation_is_refused(self):
        self.assertEqual([epc_pv.dc_cable_sections(i) for i in ("free_in_air", "single_on_surface", "touching_on_surface")], [[4, 6, 10]] * 3)
        with self.assertRaises(PvError) as ctx:
            epc_pv.dc_cable_sections("buried")
        self.assertTrue(ctx.exception.en and ctx.exception.es)

    def test_the_conductor_temperature_of_the_drop_is_the_reference_design_value(self):
        self.assertEqual(epc_pv.dc_cable_conductor_temp_c(), 70.0)
        self.assertEqual(epc_pv.dc_cable_conductor_temp_c(), float(reference()["design"]["conductor_temp_c_for_drop"]))


class Reference(unittest.TestCase):
    def test_the_reference_says_what_it_is_and_lists_its_sources_and_doubts(self):
        ref = reference()
        self.assertEqual((ref["status"], ref["label"]), ("pending review", "Research-Derived, Pending Verification"))
        self.assertTrue(ref["sources"] and ref["doubts"])
        self.assertEqual(sorted(ref["ampacity_a_at_60c_ambient"]["free_in_air"], key=int), ["4", "6", "10"])        # only what a primary document gave

    def test_the_factor_of_isc_is_the_one_datum_of_params(self):
        self.assertEqual(config.params()["strings"]["isc_factor"], 1.25)
        self.assertNotIn("isc_factor", json.dumps(reference()["design"]).replace("`strings.isc_factor`", ""))


if __name__ == "__main__":
    unittest.main()


class TotalLength(unittest.TestCase):
    def test_twice_the_run_for_every_string(self):
        self.assertEqual(epc_pv.dc_cable_total_m(3, 60), 360.0)

    def test_bad_input_is_refused(self):
        for args in ((0, 60), (True, 60), (2, 0), (2, -5)):
            with self.assertRaises(epc_pv.PvError):
                epc_pv.dc_cable_total_m(*args)
