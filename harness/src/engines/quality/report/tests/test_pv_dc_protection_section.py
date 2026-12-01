"""The DC string protection section of the PV calculation memorandum (PV-16): read from the engine row, both languages, left out without a row."""
import unittest

from epc_report.pv import dc_protection_section as S

ROW = {"array": "A1", "fuse_needed": True, "conflict": False, "lower_a": 14.5, "upper_a": 20.0, "selected_a": 16, "module_max_series_fuse_a": 20}
FREE = dict(ROW, fuse_needed=False, selected_a=None)
CLASH = dict(ROW, conflict=True, selected_a=None)


class DcProtectionSection(unittest.TestCase):
    def test_without_a_row_nothing_is_written(self):
        self.assertEqual(S.dc_protection_blocks("en", {}), [])
        self.assertIsNone(S.dc_protection_line("en", {}))

    def test_the_entry_carries_the_engine_values_in_both_languages(self):
        for lang, word in (("en", "string fuse is needed"), ("es", "hace falta fusible")):
            text = str(S.dc_protection_blocks(lang, {"dc_protection": [ROW]}))
            for value in ("14.5", "20.0", "16", word):
                self.assertIn(value, text, (lang, value))

    def test_no_fuse_and_conflict_are_stated_not_invented(self):
        self.assertIn("no string fuse is needed", str(S.dc_protection_blocks("en", {"dc_protection": [FREE]})))
        self.assertIn("cannot all be met", str(S.dc_protection_blocks("en", {"dc_protection": [CLASH]})))

    def test_the_summary_line(self):
        self.assertEqual(S.dc_protection_line("en", {"dc_protection": [ROW]}), "string fuse: a string fuse is needed")


if __name__ == "__main__":
    unittest.main()
