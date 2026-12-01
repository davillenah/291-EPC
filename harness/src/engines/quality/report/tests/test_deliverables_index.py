"""The deliverables index of a transmittal (PVW-112): matched from a catalogue given as data, in either language, and listed even when a file is not described."""
import unittest

from epc_report.core import deliverables_index as D

CAT = [
    {"match": "pv_layout_sheet", "where": "suffix", "title": {"en": "PV plant layout", "es": "Implantación de la planta FV"}, "shows": {"en": "where things go", "es": "dónde va cada cosa"},
     "calculated": {"en": "stage 3", "es": "etapa 3"}, "rendered": {"en": "stage 10", "es": "etapa 10"}},
    {"match": "pv_model_3d_step", "where": "suffix", "title": {"en": "3D STEP", "es": "3D STEP"}, "shows": {"en": "s", "es": "s"}, "calculated": {"en": "c", "es": "c"}, "rendered": {"en": "r", "es": "r"}},
    {"match": "SLD_", "where": "prefix", "title": {"en": "Single-line", "es": "Unifilar"}, "shows": {"en": "s", "es": "s"}, "calculated": {"en": "c", "es": "c"}, "rendered": {"en": "r", "es": "r"}},
    {"match": "_TABLA", "where": "contains", "title": {"en": "Table", "es": "Tabla"}, "shows": {"en": "s", "es": "s"}, "calculated": {"en": "c", "es": "c"}, "rendered": {"en": "r", "es": "r"}},
    {"match": "pv_descriptive_report", "where": "suffix", "title": {"en": "PV report", "es": "Informe FV"}, "shows": {"en": "s", "es": "s"}, "calculated": {"en": "c", "es": "c"}, "rendered": {"en": "r", "es": "r"}},
    {"match": "descriptive_report", "where": "suffix", "title": {"en": "Report", "es": "Informe"}, "shows": {"en": "s", "es": "s"}, "calculated": {"en": "c", "es": "c"}, "rendered": {"en": "r", "es": "r"}},
]
FILES = [{"name": "TGBT_pv_layout_sheet", "path": "08_PV/TGBT_pv_layout_sheet.dxf"}, {"name": "TGBT_pv_model_3d_step", "path": "05_3D/TGBT_pv_model_3d.step"},
         {"name": "SLD_TGBT_TABLA", "path": "01_SLD/SLD_TGBT_TABLA.dxf"}, {"name": "P01_pv_descriptive_report_pdf", "path": "06_DOCUMENTS/x.pdf"}, {"name": "mystery_file", "path": "06_DOCUMENTS/m.pdf"}]


class Index(unittest.TestCase):
    def test_each_file_gets_its_description_in_the_language_asked(self):
        en = D.rows(FILES, CAT, "en")["rows"]
        es = D.rows(FILES, CAT, "es")["rows"]
        self.assertEqual((en[0]["title"], es[0]["title"]), ("PV plant layout", "Implantación de la planta FV"))
        self.assertEqual((en[0]["format"], en[1]["format"]), ("DXF", "STEP"))
        self.assertEqual([r["no"] for r in en], [1, 2, 3, 4, 5])

    def test_the_longest_match_wins_and_the_format_token_is_ignored_when_the_name_matches_without_it(self):
        rows = {r["name"]: r["title"] for r in D.rows(FILES, CAT, "en")["rows"]}
        self.assertEqual(rows["P01_pv_descriptive_report_pdf"], "PV report")          # not the shorter `descriptive_report`
        self.assertEqual(rows["SLD_TGBT_TABLA"], "Table")                              # `_TABLA` (6) beats `SLD_` (4)
        self.assertEqual(rows["TGBT_pv_model_3d_step"], "3D STEP")                      # matched on the raw name, which keeps the format token

    def test_a_file_without_description_is_listed_and_counted_never_skipped(self):
        got = D.rows(FILES, CAT, "en")
        self.assertEqual(got["missing"], ["mystery_file"])
        last = got["rows"][-1]
        self.assertFalse(last["described"])
        self.assertIn("not described", last["title"])
        self.assertIn("sin descripción", D.rows(FILES, CAT, "es")["rows"][-1]["title"])

    def test_the_table_has_the_columns_of_the_cover_and_the_trace_line(self):
        t = D.table(FILES, CAT, "en")
        self.assertEqual(len(t["columns"]), 5)
        self.assertAlmostEqual(sum(s for _, s in t["columns"]), 1.0, places=6)
        self.assertEqual(len(t["rows"]), 5)
        self.assertEqual(t["rows"][0][3], "calculated in: stage 3; rendered by: stage 10")
        self.assertEqual(D.table(FILES, CAT, "es")["rows"][0][3], "calculado en: etapa 3; generado por: etapa 10")
        self.assertEqual(t["rows"][0][4], "08_PV/TGBT_pv_layout_sheet.dxf")

    def test_the_inputs_are_not_changed(self):
        import copy
        files, cat = copy.deepcopy(FILES), copy.deepcopy(CAT)
        D.table(files, cat, "es")
        self.assertEqual((files, cat), (FILES, CAT))


if __name__ == "__main__":
    unittest.main()
