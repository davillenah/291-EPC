"""PVW-112: the catalogue of deliverable descriptions (data) describes every document the stages produce and every PV sheet, in both languages, and the cover of a transmittal carries the index."""
import json
import re
import tempfile
import unittest
from pathlib import Path

from disciplines.electrical_lv import naming
from disciplines.electrical_lv.stages import rendering
from epc_report.core import deliverables_index as D

CATALOGUE = json.loads(rendering.DELIVERABLE_INDEX.read_text(encoding="utf-8"))["entries"]
FIELDS = ("title", "shows", "calculated", "rendered")
PV_SHEETS = ("pv_layout_sheet", "pv_stringing_sheet", "pv_cabling_sheet", "pv_sld_sheet", "pv_equipment_detail_sheet", "pv_irradiation_disk_sheet", "pv_shading_abacus_sheet", "pv_roof_layout_sheet")
FORMATS = ("pdf", "docx")


class Catalogue(unittest.TestCase):
    def test_every_entry_has_its_four_texts_in_english_and_spanish(self):
        for entry in CATALOGUE:
            self.assertIn(entry.get("where", "suffix"), ("suffix", "prefix", "contains"), entry["match"])
            for field in FIELDS:
                for lang in ("en", "es"):
                    self.assertTrue(entry[field][lang].strip(), (entry["match"], field, lang))

    def test_no_two_entries_have_the_same_match_and_rule(self):
        keys = [(e["match"], e.get("where", "suffix")) for e in CATALOGUE]
        self.assertEqual(len(keys), len(set(keys)))

    def test_every_document_the_stages_produce_is_described_in_each_format(self):
        files = [{"name": f"{name}_{fmt}", "path": f"06_DOCUMENTS/P_{name}.{fmt}"} for name in naming.DOCUMENT_CATALOGUE for fmt in FORMATS]
        self.assertEqual(D.rows(files, CATALOGUE, "en")["missing"], [])

    def test_every_pv_sheet_and_model_is_described(self):
        files = [{"name": f"TGBT_{s}", "path": f"08_PV/TGBT_{s}.dxf"} for s in PV_SHEETS] + [{"name": f"TGBT_pv_model_3d_{f}", "path": f"05_3D/m.{f}"} for f in ("dxf", "step", "sc", "solidcraft")]
        self.assertEqual(D.rows(files, CATALOGUE, "es")["missing"], [])

    def test_the_diagrams_and_the_plans_are_described(self):
        names = ["SLD_TGBT", "SLD_TGBT_TABLA", "MLD_TGBT", "TGBT_plan_PB", "TGBT_plan_PB_sheet", "TGBT_lighting_PB"]
        self.assertEqual(D.rows([{"name": n, "path": f"x/{n}.dxf"} for n in names], CATALOGUE, "en")["missing"], [])


class Cover(unittest.TestCase):
    FILES = [{"name": "TGBT_pv_irradiation_disk_sheet", "path": "08_PV/TGBT_pv_irradiation_disk_sheet.dxf", "sha256": "a" * 64, "code": None},
             {"name": "wind_memorandum_pdf", "path": "06_DOCUMENTS/P_wind_memorandum.pdf", "sha256": "b" * 64, "code": None}]

    def render(self, language):
        import pypdfium2 as pdfium
        index = rendering.deliverables_index(self.FILES, language)
        data = rendering.transmittal_data("TR-001", "P01", "R0", "run-1", self.FILES, [], index=index)
        with tempfile.TemporaryDirectory() as tmp:
            source, _ = rendering.render_transmittal(data, tmp, "TR-001")
            doc = pdfium.PdfDocument(str(Path(tmp) / source))
            text = "".join(doc[i].get_textpage().get_text_range() for i in range(len(doc)))
            doc.close()                         # Windows keeps the file open until the document is closed
            return re.sub(r"\s+", "", text), data      # cells wrap: compare without blanks and line breaks

    def test_the_cover_lists_the_files_and_then_the_index_in_the_project_language(self):
        text, data = self.render("en")
        for s in ("TRANSMITTAL", "DELIVERABLES INDEX", "Irradiation disk", "Wind calculation memorandum", "08_PV/TGBT_pv_irradiation_disk_sheet.dxf"):
            self.assertIn(re.sub(r"\s+", "", s), text)
        text_es, _ = self.render("es")
        for s in ("ÍNDICE DE ENTREGABLES", "Disco de irradiación", "Memoria de cálculo de viento"):
            self.assertIn(re.sub(r"\s+", "", s), text_es)
        self.assertEqual(len(data["index"]["rows"]), 2)

    def test_without_an_index_the_data_of_the_cover_is_unchanged(self):
        data = rendering.transmittal_data("TR-001", "P01", "R0", "run-1", self.FILES, [])
        self.assertNotIn("index", data)


if __name__ == "__main__":
    unittest.main()
