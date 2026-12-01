"""PV-20: the PV study report carries the DC side (string cables, fuses, frame bonding) when stage 3 computed it, each labelled Research-Derived, Pending Verification."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_pv_stage as T  # noqa: E402
from disciplines.electrical_lv.pipeline import STAGES  # noqa: E402
from disciplines.electrical_lv.stages import rendering  # noqa: E402

GIVEN = {"dc_cables": {"length_m": 60, "ambient_c": 45, "installation": "single_on_surface"}, "dc_protection": {"module_max_series_fuse_a": 25, "fuse_ratings_a": [10, 12, 15, 16, 20, 25, 30]}, "earthing": {}}


def report(extra):
    section = dict({"document": T.PV.doc()}, **extra)
    result = STAGES[2].run(T.ctx_with(section)).outputs["pv"]
    return rendering._pv_report({"result": result, "engine": {"name": "epc_pv", "version": "x"}}, "P")


def headings(rep):
    return [b["text"] for b in rep["blocks"] if b["type"] == "h"]


class PvDcReport(unittest.TestCase):
    def test_without_the_sections_the_report_is_unchanged(self):
        h = headings(report({}))
        self.assertFalse({"DC string cables", "DC string fuses", "Frame bonding"} & set(h))

    def test_the_three_sections_appear_with_the_label(self):
        rep = report(GIVEN)
        self.assertTrue({"DC string cables", "DC string fuses", "Frame bonding"} <= set(headings(rep)))
        text = " ".join(b.get("text", "") for b in rep["blocks"] if b["type"] == "p")
        self.assertGreaterEqual(text.count("Research-Derived, Pending Verification"), 3)
        self.assertIn("not sized", text)

    def test_each_section_alone(self):
        for key, heading in (("dc_cables", "DC string cables"), ("dc_protection", "DC string fuses"), ("earthing", "Frame bonding")):
            self.assertIn(heading, headings(report({key: GIVEN[key]})))


if __name__ == "__main__":
    unittest.main()


class PvCableLines(unittest.TestCase):
    def test_the_boq_gets_one_cable_line_per_sized_array_with_the_engine_length(self):
        from disciplines.electrical_lv.stages import output_stages
        section = dict({"document": T.PV.doc()}, dc_cables=GIVEN["dc_cables"])
        pv = STAGES[2].run(T.ctx_with(section)).outputs["pv"]
        lines = output_stages.pv_cable_equipment(pv)
        self.assertEqual(len(lines), sum(1 for c in pv["dc_cables"] if c["ok"]))
        strings = {a["id"]: a["strings"]["strings"] for a in pv["arrays"]}
        for line, c in zip(lines, [c for c in pv["dc_cables"] if c["ok"]]):
            self.assertEqual((line["unit"], line["quantity"]), ("m", 2.0 * strings[c["array"]] * 60))

    def test_without_cables_there_are_no_lines(self):
        from disciplines.electrical_lv.stages import output_stages
        self.assertEqual(output_stages.pv_cable_equipment({"arrays": []}), [])


class PvMemorandum(unittest.TestCase):
    """PV-32: the memorandum is its own document, made of the same stage 3 result, with the sections of a memorandum."""

    def test_stage_11_builds_it_from_the_plant_and_the_report_has_its_sections(self):
        from types import SimpleNamespace as NS
        from disciplines.electrical_lv.stages import output_stages
        section = dict({"document": T.PV.doc()}, **GIVEN)
        pv = STAGES[2].run(T.ctx_with(section)).outputs["pv"]
        docs = output_stages.DocumentsStage.pv_memorandum(NS(results={3: NS(status="ok", outputs={"pv": pv})}))
        self.assertEqual(docs["pv_memorandum"]["document"], "pv_memorandum")
        report = rendering._pv_memo_report(docs["pv_memorandum"], "P")
        heads = headings(report)
        self.assertEqual([h for h in heads if h[0].isdigit()][:3], ["1. Purpose", "2. Plant", "3. Energy"])
        self.assertIn("4. DC side", heads)
        self.assertIn("6. Open points", heads)

    def test_without_a_plant_there_is_no_memorandum(self):
        from types import SimpleNamespace as NS
        from disciplines.electrical_lv.stages import output_stages
        self.assertEqual(output_stages.DocumentsStage.pv_memorandum(NS(results={})), {})
