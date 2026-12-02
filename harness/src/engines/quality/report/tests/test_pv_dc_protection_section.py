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


LABEL = {"label": "Research-Derived, Pending Verification", "status": "pending review"}
ONE = dict(LABEL, array="A1", fuse_needed=False, conflict=False, lower_a=28.89, upper_a=44.38, selected_a=None, strings_in_parallel=1, lower_factor=1.5625, upper_factor=2.4, reverse_current_a=0.0,
           inputs={"isc_a": 18.49, "strings_in_parallel": 1, "module_max_series_fuse_a": None, "fuse_ratings_a": None})
THREE = dict(LABEL, array="A2", fuse_needed=True, conflict=False, lower_a=17.97, upper_a=20.0, selected_a=20.0, strings_in_parallel=3, lower_factor=1.5625, upper_factor=2.4, reverse_current_a=23.0,
             inputs={"isc_a": 11.5, "strings_in_parallel": 3, "module_max_series_fuse_a": 20.0, "fuse_ratings_a": [10.0, 15.0, 20.0, 25.0]})
CLASH = dict(THREE, conflict=True, selected_a=None, lower_a=30.0, upper_a=20.0)


class FixedLayout(unittest.TestCase):
    """PVW-100, C-17: the nine fields of the client standard, in order, with the arithmetic of the window and the need."""

    def text(self, lang, row):
        return str(S.dc_protection_blocks(lang, {"dc_protection": [row]}))

    def test_the_nine_fields_come_in_the_order_of_the_standard(self):
        text = self.text("en", THREE)
        order = ["Result", "Criterion", "Formula", "Inputs", "Substitution", "Intermediate results", "Evidence", "Normative reference", "Conclusion"]
        positions = [text.index(f"'{f}'") for f in order]
        self.assertEqual(positions, sorted(positions))
        for f in ("Resultado", "Criterio", "Fórmula", "Datos de entrada", "Sustitución", "Resultados intermedios", "Evidencia", "Referencia normativa", "Conclusión"):
            self.assertIn(f"'{f}'", self.text("es", THREE))

    def test_the_substitution_shows_the_reverse_current_and_the_window_and_can_be_redone(self):
        text = self.text("en", THREE)
        for v in ("(3 − 1) × 11.5 = 23 A", "module limit 20 A", "1.5625 × 11.5 = 17.97 A", "min(2.4 × 11.5, 20) = 20 A", "10, 15, 20, 25", "rating chosen 20 A"):
            self.assertIn(v, text, v)
        self.assertEqual(round(1.5625 * 11.5, 2), THREE["lower_a"])
        self.assertEqual(min(round(2.4 * 11.5, 2), 20.0), THREE["upper_a"])

    def test_one_string_has_no_reverse_current_and_a_missing_limit_is_not_available(self):
        text = self.text("en", ONE)
        self.assertIn("(1 − 1) × 18.49 = 0 A", text)
        self.assertIn("not available", text)                                         # the module limit
        self.assertIn("2.4 × 18.49 = 44.38 A", text)                                 # without a module limit the upper bound is the factor alone
        self.assertIn("no string fuse is needed", text)

    def test_a_conflict_is_stated_with_what_to_do_and_no_rating_is_invented(self):
        text = self.text("es", CLASH)
        self.assertIn("no pueden cumplirse todas", text)
        self.assertIn("no se elige corriente", text)

    def test_a_row_of_an_older_engine_keeps_the_short_entry(self):
        self.assertNotIn("'Intermediate results'", str(S.dc_protection_blocks("en", {"dc_protection": [ROW]})))


if __name__ == "__main__":
    unittest.main()
