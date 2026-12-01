"""The frame bonding section of the PV calculation memorandum (PV-17): read from the engine row, both languages, left out without a row."""
import unittest

from epc_report.pv import earthing_section as S

ROW = {"material": "copper", "lightning_protection": False, "min_mm2": 6}
NONE = {"material": "steel", "lightning_protection": True, "min_mm2": None}


class EarthingSection(unittest.TestCase):
    def test_without_a_row_nothing_is_written(self):
        self.assertEqual(S.earthing_blocks("en", {}), [])
        self.assertIsNone(S.earthing_line("en", {}))
        self.assertIsNone(S.earthing_line("en", {"earthing": NONE}))

    def test_the_entry_carries_the_engine_value_in_both_languages(self):
        self.assertIn("minimum 6 mm", str(S.earthing_blocks("en", {"earthing": ROW})))
        self.assertIn("mínimo 6 mm", str(S.earthing_blocks("es", {"earthing": ROW})))

    def test_a_missing_section_is_stated_not_guessed(self):
        self.assertIn("no source gave a minimum section", str(S.earthing_blocks("en", {"earthing": NONE})))

    def test_the_summary_line(self):
        self.assertEqual(S.earthing_line("en", {"earthing": ROW}), "frame bonding 6 mm² copper")


if __name__ == "__main__":
    unittest.main()
