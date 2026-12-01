"""The DC string cable section of the PV calculation memorandum (PV-15): read from the engine row, both languages, left out without a row."""
import unittest

from epc_report.pv import dc_cable_section as S

ROW = {"array": "A1", "length_m": 35.75, "ambient_c": 41.0, "installation": "single_on_surface", "ok": True, "section_mm2": 6, "design_current_a": 14.2, "ampacity_a": 41.3, "drop_pct": 0.856,
       "limit_pct": 1.0, "isc_factor": 1.25}
BAD = dict(ROW, ok=False, section_mm2=None, reason="the voltage drop of the largest section is above the limit")


class DcCableSection(unittest.TestCase):
    def test_without_a_row_nothing_is_written(self):
        self.assertEqual(S.dc_cable_blocks("en", {}), [])
        self.assertIsNone(S.dc_cable_line("en", {}))
        self.assertIsNone(S.dc_cable_line("en", {"dc_cables": [BAD]}))

    def test_the_entry_carries_the_engine_values_in_both_languages(self):
        for lang, word in (("en", "copper"), ("es", "cobre")):
            text = str(S.dc_cable_blocks(lang, {"dc_cables": [ROW]}))
            for value in ("35.75", "0.856", "14.2", "41.3", word):
                self.assertIn(value, text, (lang, value))

    def test_a_string_the_table_cannot_serve_fails_with_the_reason(self):
        text = str(S.dc_cable_blocks("en", {"dc_cables": [BAD]}))
        self.assertIn("no section of the table serves the string", text)

    def test_the_summary_line(self):
        self.assertEqual(S.dc_cable_line("en", {"dc_cables": [ROW]}), "6 mm² Cu, drop 0.856 %")
        self.assertEqual(S.dc_cable_line("es", {"dc_cables": [ROW]}), "6 mm² Cu, caída 0.856 %")


if __name__ == "__main__":
    unittest.main()
