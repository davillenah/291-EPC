"""AUD-02: stage 12 runs the economic-confidentiality check of the document verifier over the text of the stage 11 documents (advisory notes)."""
import types
import unittest

from disciplines.electrical_lv.stages import package_stage as P


def context(docs):
    res = types.SimpleNamespace(status="ok", outputs={"documents": docs})
    return types.SimpleNamespace(results={P.DOCUMENTS: res}, pipeline_run_id="run-1")


class EconomicFindings(unittest.TestCase):
    def test_a_figure_with_a_currency_is_a_note_with_both_languages(self):
        docs = [{"name": "calculation_memo", "document": {"sections": [{"text": "Cable de 35 mm2.", "items": ["Costo total USD 20.000 del cable"]}]}}]
        out = P.economic_findings(context(docs), 7)
        self.assertEqual(len(out), 1)
        f = out[0]
        self.assertEqual((f["id"], f["severity"], f["verifier"], f["document"], f["clause"]), ("F-0007", "note", "document-check", "calculation_memo", "RG-21"))
        self.assertIn(" / ES: ", f["action"])
        self.assertNotIn("i18n", f)

    def test_a_technical_text_gives_none_and_keys_are_not_text(self):
        docs = [{"name": "project_summary", "document": {"precio": {"text": "Alimentador 3x95 mm2, In 200 A, caida 0,9 %."}}}]
        self.assertEqual(P.economic_findings(context(docs), 1), [])

    def test_an_authorised_exception_is_not_reported(self):
        docs = [{"name": "d", "document": {"t": "Monto USD 5.000 [ECON-AUTORIZADO DEC-003]"}}]
        self.assertEqual(P.economic_findings(context(docs), 1), [])

    def test_no_documents_stage_gives_none(self):
        self.assertEqual(P.economic_findings(types.SimpleNamespace(results={}, pipeline_run_id="r"), 1), [])


if __name__ == "__main__":
    unittest.main()
