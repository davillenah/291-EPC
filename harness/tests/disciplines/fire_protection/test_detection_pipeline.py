"""FDA-02 and FDA-03: the building and space model and the first fire detection pipeline (research-derived, pending verification). Independent of every other discipline: it imports only its own package and the engine."""
import copy
import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

import jsonschema

import importlib.util
from disciplines.fire_protection import pipeline, spaces

HARNESS = Path(__file__).resolve().parents[3]
EXAMPLE = json.loads((Path(__file__).parent / "fixtures" / "office_building.json").read_text(encoding="utf-8"))
SCHEMA = json.loads((HARNESS / "schemas" / "fire_protection_building.schema.json").read_text(encoding="utf-8"))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))


def building():
    return copy.deepcopy(EXAMPLE)


class SpaceModel(unittest.TestCase):
    def test_the_example_fits_the_schema_and_the_model(self):
        jsonschema.validate(EXAMPLE, SCHEMA)
        self.assertEqual(spaces.check_building(EXAMPLE), [])
        flat = spaces.spaces_of(EXAMPLE)
        self.assertEqual([s["id"] for s in flat], ["L01/S01", "L01/S02", "L01/S03", "L01/S04", "L02/S01", "L02/S02"])
        self.assertEqual((flat[0]["ceiling_type"], flat[0]["environment"], flat[0]["zone"]), ("flat", [], "Z1"))

    def test_every_problem_is_reported_in_both_languages_with_its_path(self):
        cases = [lambda b: b.pop("floors"), lambda b: b.update(standard="iso"), lambda b: b["floors"][0]["spaces"][0].update(length_m=0), lambda b: b["floors"][0]["spaces"][0].update(ceiling_type="domed"),
                 lambda b: b["floors"][0]["spaces"][0].update(environment=["lava"]), lambda b: b["floors"][0]["spaces"][1].update(id="S01"), lambda b: b["floors"].append(copy.deepcopy(b["floors"][0])),
                 lambda b: b["floors"][0].update(spaces=[]), lambda b: b["floors"][0]["spaces"][0].update(detector="flame"), lambda b: b["floors"][0]["spaces"][0].update(name=" ")]
        for edit in cases:
            bad = building()
            edit(bad)
            got = spaces.check_building(bad)
            self.assertTrue(got, edit)
            self.assertTrue(all(p["path"] and p["en"] and p["es"] for p in got))
        self.assertTrue(spaces.check_building([]))

    def test_the_schema_and_the_model_agree_on_the_main_breakers(self):
        for edit in (lambda b: b["floors"][0]["spaces"][0].pop("length_m"), lambda b: b["floors"][0]["spaces"][0].update(ceiling_type="domed"), lambda b: b.update(standard="iso")):
            bad = building()
            edit(bad)
            with self.assertRaises(jsonschema.ValidationError):
                jsonschema.validate(bad, SCHEMA)
            self.assertTrue(spaces.check_building(bad))


class Pipeline(unittest.TestCase):
    def test_the_example_runs_to_the_end_and_is_deterministic(self):
        a, b = pipeline.run(building()), pipeline.run(building())
        self.assertEqual(json.dumps(a, sort_keys=True), json.dumps(b, sort_keys=True))
        json.dumps(a, allow_nan=False)
        self.assertEqual([r["status"] for r in a["results"]], ["ok"] * 6)
        self.assertEqual([r["name"] for r in a["results"]], list(pipeline.NAMES))
        self.assertEqual((a["summary"]["label"], a["summary"]["status"], a["summary"]["stopped_at"]), ("Research-Derived, Pending Verification", "draft", None))

    def test_the_selection_follows_the_environment_and_leaves_the_special_ceiling_to_a_designer(self):
        res = pipeline.run(building())["results"]
        sel = {c["id"]: c for c in res[1]["outputs"]["selected"]}
        self.assertEqual((sel["L01/S01"]["detector"], sel["L01/S03"]["detector"], sel["L02/S02"]["detector"]), ("smoke", "heat", "heat"))
        self.assertEqual([c["id"] for c in res[1]["outputs"]["excluded"]], ["L01/S04"])
        majors = [f for f in res[1]["findings"] if f["severity"] == "major"]
        self.assertEqual([f["field"] for f in majors], ["space/L01/S04/not_designed"])
        self.assertTrue(majors[0]["value"]["en"] and majors[0]["value"]["es"])

    def test_the_layout_matches_the_engine_and_the_schedules_match_the_layout(self):
        import epc_fire_detection as F
        out = pipeline.run(building())
        memo = out["results"][2]["outputs"]["memorandum"]
        room = {r["id"]: r for r in memo["results"]["rooms"]}
        self.assertEqual(room["L01/S01"]["layout"]["count"], F.room_grid(24.0, 12.0, 7.5)["count"])
        sch = out["results"][3]["outputs"]
        self.assertEqual(len(sch["devices"]), memo["summary"]["detectors"])
        self.assertEqual(len({d["tag"] for d in sch["devices"]}), len(sch["devices"]))
        self.assertEqual(sum(z["devices"] for z in sch["zones"]), len(sch["devices"]))
        self.assertEqual({b["description"]: b["quantity"] for b in sch["boq"]}, {"Point heat detector": memo["results"]["totals"]["detectors_by_type"]["heat"], "Point smoke detector": memo["results"]["totals"]["detectors_by_type"]["smoke"]})
        self.assertTrue(all(t.split("-")[0] in ("L01", "L02") for t in (d["tag"] for d in sch["devices"])))

    def test_a_ceiling_over_the_detector_limit_is_a_major_finding(self):
        self.assertNotIn("space/L02/S02/ceiling_height", {f["field"] for f in pipeline.run(building())["results"][2]["findings"]})       # 3.5 m is under the limit
        b = building()
        b["floors"][1]["spaces"][1].update(ceiling_height_m=8.5)                  # a class "other" heat detector is limited to 7.5 m in the reference
        got = {f["field"]: f for f in pipeline.run(b)["results"][2]["findings"]}
        self.assertEqual(got["space/L02/S02/ceiling_height"]["severity"], "major")
        self.assertTrue(got["space/L02/S02/ceiling_height"]["value"]["es"])

    def test_documents_have_a_report_and_say_they_are_drafts_and_research_derived(self):
        docs = pipeline.run(building())["documents"]
        self.assertEqual(set(docs), {"fire_detection_memorandum", "device_schedule", "zone_schedule", "boq", "cause_effect_matrix", "interface_list"})
        for d in docs.values():
            self.assertEqual((d["status"], d["label"]), ("draft", "Research-Derived, Pending Verification"))
            self.assertTrue(d["report"]["title"] and d["report"]["blocks"])
        heads = [b["text"] for b in docs["fire_detection_memorandum"]["report"]["blocks"] if b["type"] == "h"]
        self.assertTrue({"1. Spaces and detector layout", "3. Battery", "5. Audibility", "Warnings", "Sources"} <= set(heads), heads)

    def test_a_bad_building_blocks_stage_1_and_stops_the_run(self):
        b = building()
        b["floors"][0]["spaces"][0]["length_m"] = -5
        out = pipeline.run(b)
        self.assertEqual([r["status"] for r in out["results"]], ["blocked"])
        self.assertEqual(out["summary"]["stopped_at"], 1)
        self.assertTrue(out["results"][0]["findings"][0]["value"]["es"])
        self.assertEqual(out["documents"], {})

    def test_a_standard_without_the_coverage_value_blocks_the_layout_with_the_reason(self):
        b = building()
        b["standard"] = "nfpa72"                      # heat detectors under NFPA 72: the research could not obtain the spacing
        out = pipeline.run(b)
        self.assertEqual(out["results"][2]["status"], "blocked")
        self.assertIn("coverage", out["results"][2]["outputs"]["reason"]["en"])
        self.assertTrue(out["results"][2]["outputs"]["reason"]["es"])
        for room in b["floors"][0]["spaces"] + b["floors"][1]["spaces"]:
            if room.get("environment"):
                room["coverage"] = {"radius_m": 7.0, "area_m2": 70.0}                  # from the detector listing
        self.assertEqual(pipeline.run(b)["results"][2]["status"], "ok")

    def test_every_space_excluded_blocks_the_run_at_the_selection(self):
        b = building()
        for floor in b["floors"]:
            for s in floor["spaces"]:
                s["ceiling_type"] = "sloped"
        out = pipeline.run(b)
        self.assertEqual((out["results"][1]["status"], out["summary"]["stopped_at"]), ("blocked", 2))

    def test_findings_follow_the_project_state_schema_fields(self):
        required = {"id", "run_id", "verifier", "severity", "document", "field", "value", "expected", "clause", "action", "evidence", "status"}
        for res in pipeline.run(building())["results"]:
            for f in res["findings"]:
                self.assertTrue(required <= set(f), f)
                self.assertIn(f["severity"], ("note", "minor", "major", "blocking"))
                self.assertTrue(f["value"]["en"] and f["value"]["es"])


class CauseAndEffect(unittest.TestCase):
    """FDA-11: the matrix and the interface list from the interfaces the project gives."""

    def matrix(self, edit=None):
        b = building()
        if edit:
            edit(b)
        return pipeline.run(b)["results"][4]

    def test_the_matrix_has_a_row_per_cause_and_a_cell_where_the_interface_acts(self):
        res = self.matrix()
        self.assertEqual(res["status"], "ok")
        m = res["outputs"]["matrix"]
        causes = [c["id"] for c in m["causes"]]
        self.assertEqual(causes, ["alarm/Z1", "alarm/Z2", "alarm/Z3", "manual_call_point", "fault", "input/SPK1"])
        cells = {(c["cause"], c["effect"]): c for c in m["cells"]}
        self.assertEqual(cells[("alarm/Z1", "NAC1")]["action"], "activate")
        self.assertEqual((cells[("alarm/Z1", "DOOR1")]["confirmation"], cells[("alarm/Z1", "DOOR1")]["delay_s"]), ("verification_delay", 30))
        self.assertNotIn(("alarm/Z2", "DOOR1"), cells)                                    # DOOR1 acts on zones Z1 and Z3 only
        self.assertIn(("manual_call_point", "NAC1"), cells)
        self.assertNotIn(("manual_call_point", "FLT1"), cells)
        self.assertEqual(cells[("fault", "FLT1")]["action"], "activate")
        self.assertTrue(all(("%s" % c, "panel_indication") in cells for c in causes))      # every cause is at least indicated on the panel

    def test_the_interface_list_carries_one_line_per_interface_with_an_empty_test_record(self):
        m = self.matrix()["outputs"]["matrix"]
        self.assertEqual([i["id"] for i in m["interface_list"]], ["NAC1", "HVAC1", "DOOR1", "LIFT1", "ARC1", "FLT1", "SPK1"])
        self.assertTrue(all(i["test_record"] == "to test at commissioning" for i in m["interface_list"]))
        self.assertEqual([e["id"] for e in m["effects"]][-1], "panel_indication")
        self.assertNotIn("SPK1", [e["id"] for e in m["effects"]])                         # an input is a cause, not an effect

    def test_without_interfaces_the_stage_says_so_and_the_run_goes_on(self):
        res = self.matrix(lambda b: b.pop("interfaces"))
        self.assertEqual((res["status"], res["outputs"]), ("ok", {"matrix": None}))
        self.assertEqual(res["findings"][0]["severity"], "note")
        out = pipeline.run(self._without())
        self.assertEqual(out["summary"]["stopped_at"], None)
        self.assertNotIn("cause_effect_matrix", out["documents"])

    def _without(self):
        b = building()
        b.pop("interfaces")
        return b

    def test_bad_interfaces_block_the_stage_with_both_languages(self):
        edits = [lambda b: b["interfaces"][0].update(system="teleporter"), lambda b: b["interfaces"][2].update(zones=["Z9"]), lambda b: b["interfaces"][2].pop("delay_s"), lambda b: b["interfaces"][1].update(id="NAC1"),
                 lambda b: b["interfaces"][0].pop("owner"), lambda b: b.update(evacuation_strategy="never"), lambda b: b["interfaces"][2].update(zones=[])]
        for edit in edits:
            res = self.matrix(edit)
            self.assertEqual(res["status"], "blocked", edit)
            self.assertTrue(all(f["value"]["en"] and f["value"]["es"] and f["severity"] == "major" for f in res["findings"]))

    def test_a_phased_evacuation_needs_the_sequence_of_the_fire_strategy_and_says_so(self):
        res = self.matrix(lambda b: b.update(evacuation_strategy="phased"))
        self.assertEqual(res["status"], "ok")
        majors = [f for f in res["findings"] if f["severity"] == "major"]
        self.assertEqual([f["field"] for f in majors], ["cause_effect/NAC1/evacuation_sequence"])
        fixed = self.matrix(lambda b: (b.update(evacuation_strategy="phased"), b["interfaces"][0].update(trigger="zones", zones=["Z1"])))
        self.assertFalse([f for f in fixed["findings"] if f["severity"] == "major"])

    def test_the_documents_are_tables_with_the_matrix_and_the_list(self):
        docs = pipeline.run(building())["documents"]
        rows = docs["cause_effect_matrix"]["report"]["blocks"][1]["rows"]
        self.assertEqual(rows[0][0], "alarm/Z1")
        self.assertIn("verification_delay 30 s", " ".join(str(c) for c in rows[0]))
        self.assertEqual(len(docs["interface_list"]["report"]["blocks"][1]["rows"]), 7)


def _load_cli():
    path = Path(__file__).resolve().parents[3] / "tools" / "fire_detection_cli.py"
    spec = importlib.util.spec_from_file_location("fire_detection_cli", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


cli = _load_cli()


class Adapter(unittest.TestCase):
    def test_the_command_writes_the_run_and_the_documents(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "b.json"
            src.write_text(json.dumps(EXAMPLE), encoding="utf-8")
            out, err = io.StringIO(), io.StringIO()
            with redirect_stdout(out), redirect_stderr(err):
                code = cli.main([str(src), "--out", str(Path(tmp) / "out")])
            self.assertEqual((code, err.getvalue()), (0, ""))
            names = {p.name for p in (Path(tmp) / "out").iterdir()}
            self.assertEqual(names, {"run.json", "fire_detection_memorandum.json", "device_schedule.json", "zone_schedule.json", "boq.json", "cause_effect_matrix.json", "interface_list.json"})

    def test_a_blocked_run_exits_1_with_both_languages_and_a_missing_file_exits_2(self):
        with tempfile.TemporaryDirectory() as tmp:
            bad = building()
            bad["floors"][0]["spaces"][0]["width_m"] = 0
            src = Path(tmp) / "b.json"
            src.write_text(json.dumps(bad), encoding="utf-8")
            err = io.StringIO()
            with redirect_stdout(io.StringIO()), redirect_stderr(err):
                self.assertEqual(cli.main([str(src), "--out", str(Path(tmp) / "o")]), 1)
            self.assertIn("ERROR (es)", err.getvalue())
            with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
                self.assertEqual(cli.main([str(Path(tmp) / "none.json"), "--out", str(Path(tmp) / "o2")]), 2)


if __name__ == "__main__":
    unittest.main()
