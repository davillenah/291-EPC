"""PRB-04 (MVP): a circuit that no single conductor up to 300 mm2 can carry gets a clear finding that parallel conductors are not calculated.

Before this, the engine returned the largest section (300 mm2) with no Iz and a drop of 0, and the only finding was the generic 'conductor does not meet the criteria':
a reader could take 300 mm2 as the size. The harness still does not calculate conductors in parallel (their factors are norm values pending review); it says so.
"""
import copy
import json
import types
import unittest
from pathlib import Path

import jsonschema

from disciplines.electrical_lv.stages import calc_stages as CS



def findings(context, rows):
    """`FeederSizingStage.findings` called with the little it reads from the stage (its flags, its slug and its texts)."""
    stage = types.SimpleNamespace(flags=CS.FeederSizingStage.flags, spec=types.SimpleNamespace(slug="feeder_sizing"), PARALLEL_ACTION=CS.FeederSizingStage.PARALLEL_ACTION)
    return CS.FeederSizingStage.findings(stage, context, rows)

ROWS = [{"circuit": "C-01", "in_a": 1000, "ib_a": 900.0, "s_mm2": 300, "iz_a": None, "compliant": False, "overload_ok": False, "coordination_ok": True},
        {"circuit": "C-02", "in_a": 63, "ib_a": 60.0, "s_mm2": 25, "iz_a": 77.0, "compliant": True, "overload_ok": True, "coordination_ok": True},
        {"circuit": "C-03", "in_a": 63, "ib_a": 60.0, "s_mm2": 25, "iz_a": 77.0, "compliant": False, "overload_ok": True, "coordination_ok": True}]
CONTEXT = types.SimpleNamespace(pipeline_run_id="run-1")


class ParallelNeeded(unittest.TestCase):
    def test_the_circuit_no_section_fits_gets_a_specific_finding_and_not_the_generic_one(self):
        found = {f["field"]: f for f in findings(CONTEXT, copy.deepcopy(ROWS))}
        parallel = found["C-01/parallel_needed"]
        self.assertEqual((parallel["severity"], parallel["document"], parallel["clause"]), ("major", "feeder_sizing", "PRB-04: conductors in parallel are not calculated"))
        self.assertIn("300 mm2", parallel["action"])
        self.assertIn("NOT a valid size", parallel["action"])
        self.assertIn(" / ES: ", parallel["action"])
        self.assertNotIn("C-01/compliant", found)                    # replaced, not repeated
        self.assertIn("C-01/overload_ok", found)                     # the other verdicts of the engine are still reported
        self.assertIn("C-03/compliant", found)                       # a circuit that fails for another reason keeps the generic finding (it has an Iz)
        self.assertNotIn("C-02/compliant", found)

    def test_the_finding_fits_the_project_state_schema(self):
        schema = json.loads((Path(__file__).resolve().parents[2] / "schemas" / "master_project_state.schema.json").read_text(encoding="utf-8"))
        item = schema["properties"]["open_findings"]["items"]
        for f in findings(CONTEXT, copy.deepcopy(ROWS)):
            with self.subTest(field=f["field"]):
                jsonschema.validate(f, item)

    def test_ids_are_consecutive(self):
        ids = [f["id"] for f in findings(CONTEXT, copy.deepcopy(ROWS))]
        self.assertEqual(ids, [f"F-{i:04d}" for i in range(1, len(ids) + 1)])

    def test_the_real_engine_gives_the_signal_the_stage_reads(self):
        """The signal is the engine's own: no section fits means `cumple` False and no Iz (so a failing circuit that has an Iz is not mistaken for it)."""
        from epc_drawing import board_design as B
        data = {"board": {"name": "T", "voltage_v": 380, "system": "TN-S", "icc_ka": 25, "fp_default": 0.85, "frequency_hz": 50, "project": "P", "feeder_length_m": 20},
                "circuits": [{"tag": "C-01", "description": "BIG", "load": 900, "unit": "A", "topology": "single", "phase": "3F", "length_m": 80, "kind": "mccb"},
                             {"tag": "C-02", "description": "NORMAL", "load": 60, "unit": "A", "topology": "single", "phase": "3F", "length_m": 30, "kind": "mccb"}], "titleblock": {}}
        res = B.calculate(data, None)
        self.assertEqual((res["detalle"]["C-01"]["cumple"], res["detalle"]["C-01"]["iz_a"]), (False, None))
        self.assertTrue(res["detalle"]["C-02"]["cumple"] and res["detalle"]["C-02"]["iz_a"])
        self.assertTrue(any("usar paralelo" in a for a in res["avisos"]))


if __name__ == "__main__":
    unittest.main()
