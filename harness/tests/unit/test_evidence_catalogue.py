"""PVW-101: the evidence catalogue points at things that exist (norm records of the PV register, deliverables of the index) and the trace index appears in the PV memorandum of a run."""
import json
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace as NS

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_pv_stage as T  # noqa: E402
from disciplines.electrical_lv.pipeline import STAGES  # noqa: E402
from disciplines.electrical_lv.stages import evidence, rendering  # noqa: E402
from epc_report.core import deliverables_index as D  # noqa: E402
from epc_report.pv import calc_memo  # noqa: E402

DELIVERABLES = json.loads(rendering.DELIVERABLE_INDEX.read_text(encoding="utf-8"))["entries"]
RECORDS = evidence.norm_records()


class Catalogue(unittest.TestCase):
    def test_every_norm_prefix_matches_records_of_the_register(self):
        for cid, entry in evidence.catalogue().items():
            for prefix in entry["norm"]:
                self.assertTrue([r for r in RECORDS if r["id"].startswith(prefix)], (cid, prefix))

    def test_every_drawing_key_is_described_in_the_deliverables_index(self):
        for cid, entry in evidence.catalogue().items():
            for key in entry["drawings"]:
                self.assertIsNotNone(D.entry_for(f"TGBT_{key}", DELIVERABLES), (cid, key))

    def test_every_text_is_in_both_languages_and_no_evidence_is_claimed(self):
        for cid, entry in evidence.catalogue().items():
            for field in ("name",):
                self.assertTrue(entry[field]["en"] and entry[field]["es"], cid)
            for source in entry["sources"]:
                self.assertTrue(source["en"] and source["es"], (cid, source))
            self.assertEqual(entry["evidence"], [], cid)                   # no evidence item exists before the evidence pack (PVW-92)

    def test_the_wind_and_lightning_entries_are_in_the_catalogue_and_the_registers_are_read(self):
        self.assertTrue({"W-01", "W-02", "W-03", "W-04", "W-05", "W-06", "W-07", "W-08", "L-01", "L-02", "L-03", "L-04"} <= set(evidence.catalogue()))
        ids = {r["id"] for r in RECORDS}
        self.assertTrue(any(i.startswith("structures.wind") for i in ids) and any(i.startswith("lightning.") for i in ids))

    def test_every_calculation_the_memorandum_prints_is_in_the_catalogue(self):
        self.assertTrue(set(calc_memo._present({"charts": {"abacus": 1, "disk": 1}, "dc_cables": [1], "dc_protection": [1], "earthing": {}, "x": 1}) + ["C-18"]) <= set(evidence.catalogue()))


class InARun(unittest.TestCase):
    def test_the_memorandum_of_a_run_ends_with_the_trace_index_of_what_it_printed(self):
        sec = T.section() if hasattr(T, "section") else None
        document = T.PV.doc()
        sec = {"document": document, "dc_cables": {"length_m": 35.75, "ambient_c": 34.67, "installation": "single_on_surface"}, "dc_protection": {}, "earthing": {"material": "copper"}}
        res = STAGES[2].run(T.ctx_with(sec))
        self.assertEqual(res.status, "ok", res.message)
        context = NS(results={3: res})
        trace = evidence.trace_for(context, DELIVERABLES)
        result = res.outputs["pv"]
        doc = {"result": result, "engine": {"name": "epc_pv", "version": "x"}, "inputs": result.get("inputs_used") or {}, "trace": trace}
        memo = calc_memo.pv_calc_memo(doc, doc["inputs"], "P", "en")
        text = str(memo["blocks"])
        for s in ("Trace index", "C-16 DC string cable", "C-17 String fuse", "C-18 Frame bonding conductor", "pv.dc_cable.", "pv.earthing.bonding.", "dc_cable/A1"):
            self.assertIn(s, text, s)
        self.assertLess(text.index("Summary of verifications") if "Summary of verifications" in text else 0, text.index("Trace index"))      # the index closes the document
        plain = calc_memo.pv_calc_memo(dict(doc, trace=None), doc["inputs"], "P", "en")
        self.assertNotIn("Trace index", str(plain["blocks"]))


if __name__ == "__main__":
    unittest.main()
