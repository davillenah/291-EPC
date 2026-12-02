"""PV-16: the string fuse window. Research-Derived, Pending Verification (data/dc_protection_reference.json); the tests check the arithmetic, the conflict and the refusals."""
import unittest

import epc_pv
from epc_pv import PvError, string_fuse

RATINGS = [10, 12, 15, 16, 20, 25]
ISC = 11.5


class StringFuse(unittest.TestCase):
    def test_the_window_uses_the_stricter_lower_bound_and_the_smaller_upper_bound(self):
        got = string_fuse(ISC, 3, module_max_series_fuse_a=20, fuse_ratings_a=RATINGS)
        self.assertAlmostEqual(got["lower_a"], 1.5625 * ISC, delta=0.01)          # 1.25 x 1.25 meets the 1.5 of the other reading as well
        self.assertEqual(got["upper_a"], 20.0)                                       # the module limit is under 2.4 x Isc = 27.6 A
        self.assertEqual(got["selected_a"], 20)
        self.assertFalse(got["conflict"])
        self.assertEqual(got["label"], "Research-Derived, Pending Verification")

    def test_without_a_module_limit_the_window_goes_up_to_2_4_isc_and_the_need_is_unknown(self):
        got = string_fuse(ISC, 3, fuse_ratings_a=RATINGS)
        self.assertEqual((got["fuse_needed"], got["upper_a"]), (None, 27.6))
        self.assertTrue(any("module maximum series fuse" in r for r in got["reasons"]))

    def test_a_fuse_is_needed_only_when_the_reverse_current_can_exceed_the_module_limit(self):
        self.assertTrue(string_fuse(ISC, 3, module_max_series_fuse_a=20)["fuse_needed"])        # 2 x 11.5 = 23 A above 20 A
        self.assertFalse(string_fuse(ISC, 2, module_max_series_fuse_a=20)["fuse_needed"])       # 11.5 A is not
        self.assertFalse(string_fuse(ISC, 1)["fuse_needed"])                                     # one string: never

    def test_no_fuse_is_chosen_when_none_is_needed_or_the_list_is_missing_or_empty_of_the_window(self):
        self.assertIsNone(string_fuse(ISC, 2, module_max_series_fuse_a=20, fuse_ratings_a=RATINGS)["selected_a"])
        none_given = string_fuse(ISC, 3, module_max_series_fuse_a=20)
        self.assertIsNone(none_given["selected_a"])
        self.assertTrue(any("catalogue" in r for r in none_given["reasons"]))
        outside = string_fuse(ISC, 3, module_max_series_fuse_a=20, fuse_ratings_a=[10, 12, 15])
        self.assertIsNone(outside["selected_a"])
        self.assertTrue(any("no rating" in r for r in outside["reasons"]))

    def test_a_module_limit_under_the_lower_bound_is_a_conflict_and_chooses_nothing(self):
        got = string_fuse(ISC, 3, module_max_series_fuse_a=15, fuse_ratings_a=RATINGS)
        self.assertTrue(got["conflict"])
        self.assertIsNone(got["selected_a"])
        self.assertTrue(got["message"]["en"] and got["message"]["es"])

    def test_bad_inputs_are_refused_in_both_languages(self):
        for args, kw in (((0, 3), {}), ((ISC, 0), {}), ((ISC, 2.5), {}), ((ISC, True), {}), ((ISC, 3), {"module_max_series_fuse_a": -1}), ((ISC, 3), {"fuse_ratings_a": [0]})):
            with self.subTest(args=args, kw=kw), self.assertRaises(PvError) as ctx:
                string_fuse(*args, **kw)
            self.assertTrue(ctx.exception.en and ctx.exception.es)


class Reference(unittest.TestCase):
    def test_the_reference_is_pending_and_keeps_the_conflict_and_the_doubts(self):
        ref = epc_pv.dc_protection_reference()
        self.assertEqual((ref["status"], ref["label"]), ("pending review", "Research-Derived, Pending Verification"))
        self.assertEqual((ref["string_fuse"]["lower_factor"]["iec_60364_7_712"], ref["string_fuse"]["lower_factor"]["nec_690_8_690_9"]), (1.5, 1.25 * 1.25))
        self.assertTrue(ref["sources"] and ref["doubts"])

    def test_the_notes_say_what_is_not_sized_in_both_languages(self):
        notes = {n["id"]: n for n in epc_pv.dc_protection_notes()}
        self.assertEqual(sorted(notes), ["dc_isolator", "dc_spd", "rapid_shutdown", "rcd"])
        for n in notes.values():
            self.assertTrue(n["en"] and n["es"] and n["source"])
        self.assertIn("NOT confirmed", notes["dc_isolator"]["en"])


class Trace(unittest.TestCase):
    def test_the_answer_carries_the_arithmetic_of_the_window_and_the_need(self):
        got = epc_pv.string_fuse(11.5, 3, module_max_series_fuse_a=20, fuse_ratings_a=[10, 15, 20, 25])
        i = got["inputs"]
        self.assertEqual((i["isc_a"], i["strings_in_parallel"], i["module_max_series_fuse_a"], i["fuse_ratings_a"]), (11.5, 3, 20.0, [10.0, 15.0, 20.0, 25.0]))
        self.assertEqual(got["reverse_current_a"], round((3 - 1) * 11.5, 2))
        self.assertEqual(got["lower_a"], round(got["lower_factor"] * 11.5, 2))
        self.assertEqual(got["upper_a"], round(min(got["upper_factor"] * 11.5, 20.0), 2))

    def test_one_string_has_no_reverse_current_and_a_missing_limit_is_none(self):
        got = epc_pv.string_fuse(11.5, 1)
        self.assertEqual((got["reverse_current_a"], got["inputs"]["module_max_series_fuse_a"], got["inputs"]["fuse_ratings_a"]), (0.0, None, None))


if __name__ == "__main__":
    unittest.main()
