"""Transmittal document: A4 pages, every text given by the caller, long tables continue on the next page."""
import tempfile
import unittest
from pathlib import Path

DATA = {"title": "TRANSMITTAL", "subtitle": "TR-002", "header": [["Proyecto", "Nave de mecanizado (CUYO-2026-004)"], ["Cliente", "Metalúrgica Cuyo"]],
        "columns": [["N°", 0.07], ["Código", 0.25], ["Descripción", 0.48], ["Formatos", 0.20]],
        "rows": [["1", "CUYO-ELE-001", "Unifilar TGBT-02 hoja 1", "DXF, PDF"]], "sections": [["Observaciones", "Sin observaciones."]],
        "footer": "Emitido por Oficina", "page_label": "Página {n} de {total}"}


class TestTransmittalPdf(unittest.TestCase):
    def render(self, data):
        from epc_report.core.transmittal_pdf import render
        out = Path(self.tmp.name) / "t.pdf"
        render(data, out)
        import pypdfium2 as pdfium
        return pdfium.PdfDocument(str(out))

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()

    def tearDown(self):
        self.tmp.cleanup()

    def test_one_page_a4_with_the_given_texts(self):
        doc = self.render(DATA)
        self.assertEqual(len(doc), 1)
        w, h = doc[0].get_size()
        self.assertAlmostEqual(w / 72 * 25.4, 210, delta=2)
        self.assertAlmostEqual(h / 72 * 25.4, 297, delta=2)
        text = doc[0].get_textpage().get_text_range()
        for s in ("TRANSMITTAL", "TR-002", "Metalúrgica Cuyo", "CUYO-ELE-001", "Observaciones", "Página 1 de 1"):
            self.assertIn(s, text)

    def test_a_long_table_continues_with_its_header_and_numbers_the_pages(self):
        rows = [[str(i), f"CUYO-ELE-{i:03d}", "Descripción larga del documento " * 3, "DXF, PDF"] for i in range(1, 80)]
        doc = self.render({**DATA, "rows": rows})
        self.assertGreater(len(doc), 1)
        first, last = (doc[0].get_textpage().get_text_range(), doc[len(doc) - 1].get_textpage().get_text_range())
        self.assertIn(f"Página 1 de {len(doc)}", first)
        self.assertIn(f"Página {len(doc)} de {len(doc)}", last)
        self.assertIn("CUYO-ELE-079", last)
        self.assertIn("Código", doc[1].get_textpage().get_text_range())           # the header repeats


    def test_the_deliverables_index_is_a_second_table_that_continues_on_the_next_page(self):
        index = {"title": "DELIVERABLES INDEX", "files_title": "FILES AND CHECK VALUES", "columns": [["No", 0.1], ["Deliverable", 0.4], ["What it shows", 0.5]],
                 "rows": [[str(i), f"Deliverable {i}", "A plain-language description of what the file shows. " * 2] for i in range(1, 60)]}
        doc = self.render({**DATA, "index": index})
        self.assertGreater(len(doc), 1)
        text = "".join(doc[i].get_textpage().get_text_range() for i in range(len(doc)))
        for s in ("DELIVERABLES INDEX", "FILES AND CHECK VALUES", "Deliverable 1", "Deliverable 59", "CUYO-ELE-001"):
            self.assertIn(s, text)
        self.assertLess(text.index("DELIVERABLES INDEX"), text.index("CUYO-ELE-001"))      # the index comes before the list of files

    def test_without_an_index_the_cover_is_as_before(self):
        self.assertEqual(len(self.render(DATA)), 1)
        self.assertNotIn("DELIVERABLES INDEX", self.render(DATA)[0].get_textpage().get_text_range())

    def test_the_package_trace_comes_after_the_files_and_before_the_notes(self):
        trace = {"title": "T", "forward_title": "FROM CALCULATION TO SUPPORT", "backward_title": "FROM SUPPORT TO CALCULATION", "forward_columns": ["Calculation", "Document", "Norm"],
                 "forward": [["C-05 Series", "PV memorandum", "N-01"], ["W-01 Pressure", "Wind memorandum", "N-02"]], "backward_columns": ["Code", "Item", "Used by"],
                 "backward": [["N-01", "A rule", "C-05"], ["N-02", "Another rule", "W-01"]]}
        text = self.render({**DATA, "trace": trace})[0].get_textpage().get_text_range()
        for s in ("FROM CALCULATION TO SUPPORT", "W-01 Pressure", "FROM SUPPORT TO CALCULATION", "Another rule"):
            self.assertIn(s, text)
        self.assertLess(text.index("CUYO-ELE-001"), text.index("FROM CALCULATION TO SUPPORT"))
        self.assertLess(text.index("FROM SUPPORT TO CALCULATION"), text.index("Sin observaciones"))


if __name__ == "__main__":
    unittest.main()
