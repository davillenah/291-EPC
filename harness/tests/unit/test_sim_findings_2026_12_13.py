"""The fixes of the findings of sim-020 to sim-022 (PVW-113 to PVW-117): the TT default, the storage questions, the unit of the structure data, the memorandum headings and the two languages."""
import sys
import unittest
from pathlib import Path

HARNESS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(HARNESS / "tools" / "landing"))

import definition                                                                                   # noqa: E402
import epc_lightning.memorandum as lightning_doc                                                    # noqa: E402
import epc_structures.messages as structure_texts                                                   # noqa: E402
from disciplines.electrical_lv.intake.form import DEFAULT_EARTHING, with_defaults                   # noqa: E402
from disciplines.electrical_lv.stages import pv_structure, pv_structure_loads                       # noqa: E402
from epc_report.pv.calc_memo import numbered                                                        # noqa: E402

RESULT = {"layout": {"table": {"width_m": 18.5, "slope_m": 4.8}, "tilts_deg": {"A1": 30}, "counts": {"tables": 8}, "tables": [{"modules": 28}] * 7 + [{"modules": 25}]}, "counts": {"modules": 221}}


class Defaults(unittest.TestCase):
    def test_an_earthing_scheme_not_given_is_tt_and_says_so(self):
        got = with_defaults({"supply": {}, "definition": {"unknown": ["supply.earthing_system", "supply.short_circuit_level"]}})
        self.assertEqual(got["supply"]["earthing_system"], DEFAULT_EARTHING)
        self.assertIn("not given by the client", got["supply"]["earthing_origin"])
        self.assertEqual(got["definition"]["unknown"], ["supply.short_circuit_level"])

    def test_a_given_scheme_and_an_off_grid_plant_are_left_alone(self):
        for answers in ({"supply": {"earthing_system": "TN"}}, {"supply": {}, "definition": {"connection_type": "off_grid"}}):
            self.assertIs(with_defaults(answers), answers)


class Storage(unittest.TestCase):
    def test_an_off_grid_plant_is_asked_for_its_storage_and_told_it_is_not_sized(self):
        codes = [g["code"] for g in definition._storage_gaps({"definition.connection_type": "off_grid"}, ("electrical", "pv"), set())]
        self.assertEqual(codes, ["storage_ask"] * 4 + ["storage_unsupported"])

    def test_the_array_study_runs_only_when_asked_for(self):
        flat = {"definition.connection_type": "hybrid", **{p: 2 for p in definition.STORAGE_NEEDS}, "definition.storage_need.array_only": "yes"}
        self.assertEqual(definition._storage_gaps(flat, ("pv",), set()), [])
        self.assertEqual(definition._storage_gaps({"definition.connection_type": "grid_tied"}, ("pv",), set()), [])


class StructureUnit(unittest.TestCase):
    def section(self, **data):
        return {"layout": {"front_clearance_m": 0.8}, "structure": {"structure": data}}

    def test_data_per_table_give_one_table_and_its_modules(self):
        self.assertEqual(pv_structure._layout_table(self.section(data_per="table"), RESULT)["length_m"], 18.5)
        self.assertEqual(pv_structure_loads.table_modules(RESULT, True), 28)

    def test_data_of_the_plant_or_not_stated_give_the_whole_run(self):
        for data in ({"data_per": "plant"}, {}):
            self.assertEqual(pv_structure._layout_table(self.section(**data), RESULT)["length_m"], 148.0)
        self.assertEqual(pv_structure_loads.table_modules(RESULT), 221)


class Texts(unittest.TestCase):
    def test_the_headings_are_numbered_in_order(self):
        got = numbered([{"type": "h", "text": "1. A"}, {"type": "p", "text": "3. not a heading"}, {"type": "h", "text": "6. B"}, {"type": "h", "text": "6. C"}, {"type": "h", "text": "[C-16] D"}])
        self.assertEqual([b["text"] for b in got], ["1. A", "3. not a heading", "2. B", "3. C", "[C-16] D"])

    def test_every_warning_and_source_has_both_languages(self):
        pairs = lightning_doc._warnings() + [lightning_doc.text(c) for c in lightning_doc.SOURCE_CODES]
        pairs += [structure_texts.text(c, **({"length": "148"} if c == "warn_long" else {})) for c in structure_texts.MESSAGES if c.startswith(("warn_", "src_"))]
        for pair in pairs:
            self.assertTrue(pair["en"] and pair["es"] and pair["en"] != pair["es"], pair)


if __name__ == "__main__":
    unittest.main()
