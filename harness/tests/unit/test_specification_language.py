"""SPC-01: the specification is written in the language of the project (English or Spanish), from one pair of texts per line; figures and names are data and stay as they are."""
import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_building_intake as T  # noqa: E402

from disciplines.electrical_lv.stages import specification  # noqa: E402


def texts(document):
    """Every text of a specification, in order: titles, paragraphs, list items, gaps (text and who), table headers and cells."""
    out = []
    for s in document["sections"]:
        out.append(s["title"])
        for b in s["blocks"]:
            if b["type"] == "paragraph":
                out.append(b["text"])
            elif b["type"] == "list":
                out += b["items"]
            elif b["type"] == "gap":
                out += [b["text"], b["who"]]
            elif b["type"] == "table":
                out += b["columns"] + [c for row in b["rows"] for c in row]
    return [str(t) for t in out]


class SpecificationLanguage(unittest.TestCase):
    def build(self, language):
        helper = T.CableListTests()
        ctx, docs, _ = helper.documents(True)
        ctx.profile = dict(ctx.profile or {}, **({"language": language} if language else {}))
        by_name = {d["name"]: d["document"] for d in docs.outputs["documents"]}
        self.context, self.docs = ctx, by_name
        return specification.build(ctx, {**{k: v for k, v in by_name.items() if k != "specification"}})

    def test_english_is_the_default_and_the_structure_is_the_same_in_both_languages(self):
        none, en, es = self.build(None), self.build("en"), self.build("es")
        self.assertEqual(none, en)
        for a, b in ((en, es),):
            self.assertEqual([s["id"] for s in a["sections"]], [s["id"] for s in b["sections"]])
            self.assertEqual([[blk["type"] for blk in s["blocks"]] for s in a["sections"]], [[blk["type"] for blk in s["blocks"]] for s in b["sections"]])
            self.assertEqual(len(texts(a)), len(texts(b)))
            self.assertEqual(len(a["gaps"]), len(b["gaps"]))

    def test_the_kinds_of_load_have_a_spanish_word(self):
        from disciplines.electrical_lv.stages import mappings
        self.assertEqual(sorted(specification.KIND_ES), sorted(mappings.KIND_TAG_PREFIX))

    def test_the_spanish_document_has_no_english_fixed_text_left(self):
        en, es = texts(self.build("en")), texts(self.build("es"))
        same = sorted({a for a, b in zip(en, es) if a == b and any(c.isalpha() for c in a)})
        # equal on purpose: codes and names the data gives (materials, insulations, the kinds of circuit of the engine, the project's own names) and units
        codes = {"cu", "al", "pvc", "xlpe", "motor", "seccional", "terminal", "In (A)", "Ib (A)", "material", "BN", "CN"}
        project_names = set()

        def collect(node):
            if isinstance(node, str):
                project_names.add(node)
            elif isinstance(node, dict):
                [collect(v) for v in node.values()]
            elif isinstance(node, list):
                [collect(v) for v in node]
        collect(self.context.loads)
        collect(self.context.profile)
        collect(self.docs)                                   # the cable list, the terminal list...: names and tags the engines give
        self.assertEqual([w for w in same if w not in codes and w not in project_names and not any(ch in w for ch in "_.-/:")], [])
        fixed = [(a, b) for a, b in zip(en, es) if a != b]
        self.assertGreater(len(fixed), 40)

    def test_the_figures_are_the_same_numbers_in_both_languages(self):
        en, es = self.build("en"), self.build("es")
        for a, b in zip(en["sections"], es["sections"]):
            ta = [blk["rows"] for blk in a["blocks"] if blk["type"] == "table"]
            tb = [blk["rows"] for blk in b["blocks"] if blk["type"] == "table"]
            if a["id"] in ("6", "8"):                                                     # the tables of the run: protections, conductors, limits
                self.assertEqual(ta, tb)

    def test_the_gaps_say_who_in_the_language_of_the_project(self):
        es = self.build("es")
        self.assertTrue(all(g["text"].startswith("[DEFINIR]") for g in es["gaps"]))
        self.assertIn("ingeniero de registro", {g["who"] for g in es["gaps"]})
        self.assertIn("engineer of record", {g["who"] for g in self.build("en")["gaps"]})


if __name__ == "__main__":
    unittest.main()
