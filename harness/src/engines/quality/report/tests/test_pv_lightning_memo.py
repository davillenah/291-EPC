"""The lightning memorandum report built from the real engine document (PVW-100): nine fields, both languages, substitutions repeatable, entries left out when the client gave no data."""
import copy
import json
import pathlib
import unittest

from epc_report.pv import lightning_memo as L

DOC = json.loads((pathlib.Path(__file__).parent / "fixtures" / "lightning_memo_doc.json").read_text(encoding="utf-8"))      # the document epc_lightning gives for its example structure
ORDER = ["Result", "Criterion", "Formula", "Inputs", "Substitution", "Intermediate results", "Evidence", "Normative reference", "Conclusion"]


def text(doc, lang="en"):
    return str(L.lightning_report(doc, "P", lang)["blocks"])

TRACE = {"catalogue": {"L-01": {"name": {"en": "n", "es": "n"}, "norm": ["x.rule"], "sources": [{"en": "Client data", "es": "Datos del cliente"}], "drawings": [], "assumptions": [], "evidence": []}},
         "norm_records": [{"id": "x.rule", "title": {"en": "A rule", "es": "Una regla"}, "status": "pending"}], "findings": [], "drawings": []}


class Trace(unittest.TestCase):
    def test_the_trace_index_closes_the_memorandum_and_the_entries_present_follow_the_data(self):
        self.assertNotIn("Trace index", text(DOC))
        self.assertIn("Trace index", str(L.lightning_report(DOC, "P", "en", TRACE)["blocks"]))
        self.assertEqual(L.present(DOC), ["L-01", "L-02", "L-03", "L-04"])
        bare = copy.deepcopy(DOC)
        del bare["results"]["exposure"]["risk"]
        bare["results"]["protection"] = {}
        bare["results"]["earthing"] = {}
        self.assertEqual(L.present(bare), ["L-01"])


class Report(unittest.TestCase):
    spec = DOC

    def test_four_entries_in_order_each_with_its_nine_fields(self):
        t = text(self.spec)
        pos = [t.index(f"[L-0{n}]") for n in (1, 2, 3, 4)]
        self.assertEqual(pos, sorted(pos))
        first = t[pos[0]:pos[1]]
        p = [first.index(f"'{f}'") for f in ORDER]
        self.assertEqual(p, sorted(p))

    def test_the_substitutions_can_be_repeated_from_the_numbers_shown(self):
        t = text(self.spec)
        self.assertIn("A_d = 134 × 1.5 + 2 × (3 × 7.5) × (134 + 1.5) + π × (3 × 7.5)² =", t)
        self.assertIn("R = 2.2", t)                                                         # the small risk is written as a power of ten, never as 0.00
        self.assertIn("10^-", t)
        self.assertIn("I_B = 0.116 / √0.5 =", t)
        self.assertIn("GPR = 2000 × 5 = 10,000 V", t)
        self.assertIn("n = ceil(30 / (0.8 × 10)) = 4, R = 30 / (4 × 0.8) = 9.375 Ω", t)

    def test_spanish_and_missing_data(self):
        es = text(self.spec, "es")
        for w in ("[L-01] Exposición de la estructura a los rayos", "Sustitución", "Referencia normativa", "10.000 V"):
            self.assertIn(w, es, w)
        self.assertIn("(aislada)", es)
        bare = copy.deepcopy(self.spec)
        del bare["results"]["exposure"]["risk"]
        bare["results"]["protection"] = {}
        bare["results"]["earthing"] = {}
        t = text(bare)
        self.assertIn("[L-01]", t)
        for n in ("[L-02]", "[L-03]", "[L-04]"):
            self.assertNotIn(n, t)
        for w in ("Not available", "Lightning risk: not available", "Protection by the rolling sphere: not available", "Earthing and touch and step voltages: not available"):
            self.assertIn(w, t, w)
        self.assertIn("No disponible", text(bare, "es"))
        self.assertNotIn("Not available", text(self.spec))
        level_only = copy.deepcopy(self.spec)
        del level_only["results"]["protection"]["rod"]
        self.assertIn("no rod given", text(level_only))


if __name__ == "__main__":
    unittest.main()
