"""The DC string cable section of the PV calculation memorandum (PV-15): read from the engine row, both languages, left out without a row."""
import unittest

from epc_report.pv import dc_cable_section as S

ROW = {"array": "A1", "length_m": 35.75, "ambient_c": 41.0, "installation": "single_on_surface", "ok": True, "section_mm2": 6, "design_current_a": 14.2, "ampacity_a": 41.3, "drop_pct": 0.856,
       "limit_pct": 1.0, "isc_factor": 1.25, "label": "Research-Derived, Pending Verification", "status": "pending review"}
FULL = dict(ROW, design_current_a=23.11, ampacity_a=67.0, inputs={"length_m": 35.75, "ambient_c": 34.67, "isc_a": 18.49, "imp_a": 17.44, "vmp_v": 41.3, "n_series": 13}, resistance_ohm_km=3.685,
            conductor_temp_c=70.0, ampacity_table_a=67.0, ambient_factor=1.0, drop_margin_pct=0.144, ampacity_margin_a=43.9)      # the values of the reference project: 6 mm2 copper at 70 C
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


class FixedLayout(unittest.TestCase):
    """PVW-100: with the arithmetic returned by the engine the entry has the nine fields of the client standard, in order, in both languages."""

    def text(self, lang, row=FULL):
        return str(S.dc_cable_blocks(lang, {"dc_cables": [row]}))

    def test_the_nine_fields_come_in_the_order_of_the_standard(self):
        text = self.text("en")
        order = ["Result", "Criterion", "Formula", "Inputs", "Substitution", "Intermediate results", "Evidence", "Normative reference", "Conclusion"]
        positions = [text.index(f"'{f}'") for f in order]
        self.assertEqual(positions, sorted(positions))
        es = self.text("es")
        for f in ("Resultado", "Criterio", "Fórmula", "Datos de entrada", "Sustitución", "Resultados intermedios", "Evidencia", "Referencia normativa", "Conclusión"):
            self.assertIn(f"'{f}'", es)

    def test_the_substitution_shows_the_numbers_of_the_engine_and_can_be_redone(self):
        text = self.text("en")
        for v in ("35.75", "3.685", "17.44", "41.3", "13", "0.856", "1.25 × 18.49 = 23.11", "67 × 1 = 67"):
            self.assertIn(v, text, v)
        redone = 100 * 2 * 35.75 * 3.685 / 1000 * 17.44 / (13 * 41.3)
        self.assertEqual(round(redone, 3), ROW["drop_pct"])

    def test_the_conclusion_uses_the_margins_of_the_engine_and_the_review_state_is_stated(self):
        text = self.text("en")
        self.assertIn("0.144 points under the limit of 1 %", text)
        self.assertIn("43.9 A over the design current", text)
        self.assertIn("Research-Derived, Pending Verification (pending review)", text)
        self.assertIn("PVW-101", text)                       # the evidence chain is stated as not linked yet, never invented

    def test_no_internal_identifier_shows_in_the_body_of_the_entry(self):
        for lang, plain in (("en", "single cable on a surface"), ("es", "un cable sobre una superficie")):
            text = self.text(lang)
            self.assertIn(plain, text)
            self.assertNotIn("single_on_surface", text)

    def test_a_row_of_an_older_engine_keeps_the_short_entry(self):
        self.assertNotIn("'Intermediate results'", self.text("en", ROW))
        self.assertIn("0.856", self.text("en", ROW))


if __name__ == "__main__":
    unittest.main()
