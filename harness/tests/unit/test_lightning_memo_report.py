"""The lightning memorandum report built from the real engine document (PVW-100): nine fields, both languages, substitutions repeatable, entries left out when the client gave no data."""
import copy
import json
import pathlib
import unittest

from epc_lightning import lightning_memorandum
from epc_report.pv import lightning_memo as L

EXAMPLE = pathlib.Path(__import__("epc_lightning").__file__).parents[2] / "examples" / "lightning_structure.json"
ORDER = ["Result", "Criterion", "Formula", "Inputs", "Substitution", "Intermediate results", "Evidence", "Normative reference", "Conclusion"]


def text(spec, lang="en"):
    return str(L.lightning_report(lightning_memorandum(spec), "P", lang)["blocks"])


class Report(unittest.TestCase):
    spec = json.loads(EXAMPLE.read_text(encoding="utf-8"))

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
        bare = copy.deepcopy(self.spec)
        for k in ("risk", "protection_level", "rods", "earthing"):
            del bare[k]
        t = text(bare)
        self.assertIn("[L-01]", t)
        for n in ("[L-02]", "[L-03]", "[L-04]"):
            self.assertNotIn(n, t)
        level_only = copy.deepcopy(self.spec)
        del level_only["rods"]
        self.assertIn("no rod given", text(level_only))


if __name__ == "__main__":
    unittest.main()
