"""SIM-05 / AUD-05: the guide to `engine_inputs` lists every section the stages read and checks what a caller gives."""
import json
import re
import unittest
from pathlib import Path

from disciplines.electrical_lv.intake import engine_inputs_guide as G

STAGES = Path(__file__).resolve().parents[2] / "src" / "disciplines" / "electrical_lv"
READ = re.compile(r"(?:inputs_of\(context\)|engine_inputs|\binputs)(?:\.get\(|\[)\"([a-z_0-9]+)\"")
# names that look like a read but are not sections of engine_inputs (`inputs` is also the manifest of inputs and other dicts)
NOT_SECTIONS = set()


class Guide(unittest.TestCase):
    def test_every_section_is_described_in_both_languages_and_has_a_known_type(self):
        for s in G.sections():
            with self.subTest(section=s["id"]):
                self.assertTrue(s["purpose"]["en"] and s["purpose"]["es"] and s["needed_when"])
                self.assertIn(s["type"], G.PYTHON_TYPES)
                self.assertTrue(s["stages"] and all(isinstance(n, int) and 1 <= n <= 12 for n in s["stages"]))
        ids = [s["id"] for s in G.sections()]
        self.assertEqual(len(ids), len(set(ids)))

    def test_the_schema_engines_exist(self):
        from epc_platform import api
        packages = {e["area"] for e in api.list_engines()["data"]["engines"]}
        for s in G.sections():
            if "related_engine" in s:
                with self.subTest(section=s["id"]):
                    self.assertIn(s["related_engine"], packages)

    def test_every_section_a_stage_reads_is_in_the_catalogue(self):
        known = {s["id"] for s in G.sections()}
        read = set()
        for path in STAGES.rglob("*.py"):
            read |= set(READ.findall(path.read_text(encoding="utf-8")))
        missing = sorted(read - known - NOT_SECTIONS)
        self.assertEqual(missing, [])
        self.assertTrue({"receptacles", "hvac", "boq", "rfq", "datasheets", "model3d", "studies", "earthing"} <= read)       # the scan itself works

    def test_a_sound_object_has_no_problems(self):
        self.assertEqual(G.check({"board": {"name": "T"}, "studies": ["motors"], "criteria_validated": False, "receptacles": {"x": 1}}), [])
        self.assertEqual(G.check(None), [])

    def test_unknown_wrong_type_and_double_derivation_are_reported_in_both_languages(self):
        got = {p["code"]: p for p in G.check({"recepticles": {"a": 1}, "studies": {"motors": 1}, "building": {"luminaires": [{"id": "L"}], "floors": [{"id": "PB"}]}, "lighting": {"a": 1}})}
        self.assertEqual(set(got), {"unknown_section", "wrong_type", "derived_twice"})
        self.assertEqual(got["unknown_section"]["section"], "recepticles")
        for p in got.values():
            self.assertTrue(p["message"] and p["i18n"]["es"]["message"])

    def test_not_an_object_and_empty_section(self):
        self.assertEqual(G.check([1])[0]["code"], "not_an_object")
        self.assertEqual([p["code"] for p in G.check({"hvac": {}})], ["wrong_type"])

    def test_every_field_name_is_read_somewhere_in_the_electrical_discipline(self):
        """Drift guard: a field the guide asks for must be a word of the stage code, so a renamed key is caught."""
        source = chr(10).join(p.read_text(encoding="utf-8") for p in STAGES.rglob("*.py"))
        for s in G.sections():
            for f in s.get("fields", []):
                with self.subTest(section=s["id"], field=f["name"]):
                    self.assertIn(f["name"], source)
                    self.assertTrue(f["question"]["en"] and f["question"]["es"])
                    self.assertIn(f["type"], G.FIELD_TYPES)

    def test_every_section_lists_its_fields_or_says_why_not(self):
        states = {"derived", "engine_input", "pass_through", "scalar", "map_of_entries", "not_traced_yet"}
        for s in G.sections():
            with self.subTest(section=s["id"]):
                self.assertTrue(("fields" in s) != ("fields_status" in s))
                if "fields_status" in s:
                    self.assertIn(s["fields_status"], states)

    def test_the_naming_entry_fields_are_the_keys_of_naming_py(self):
        from disciplines.electrical_lv import naming
        entry = next(s for s in G.sections() if s["id"] == "deliverable_names")["entry_fields"]
        self.assertEqual(sorted(f["name"] for f in entry), sorted(naming.KEYS))
        for t in naming.TYPES:
            self.assertIn(t, entry[0]["question"]["en"])

    def test_questions_exist_for_the_sections_with_fields_and_none_for_the_others(self):
        qs = G.questions("rfq")
        self.assertEqual([q["field"] for q in qs if q["required"]], ["suppliers", "currency", "response_deadline", "delivery_site", "validity_days"])
        self.assertIsNone(G.questions("hvac"))
        self.assertIsNone(G.questions("nope"))

    def test_missing_required_fields_and_wrong_field_types_are_reported_in_both_languages(self):
        got = G.check({"rfq": {"currency": "ARS", "validity_days": "30", "response_deadline": "tomorrow"}, "transformer": {"reserve_pct": 20, "secondary_v": 400}, "boq": {"allowance_pct": True}})
        codes = sorted((p["code"], p["message"].split(":")[0]) for p in got)
        self.assertIn(("missing_field", "engine_inputs.rfq.suppliers"), codes)
        self.assertIn(("missing_field", "engine_inputs.rfq.delivery_site"), codes)
        self.assertIn(("wrong_field_type", "engine_inputs.rfq.validity_days must be of type integer."), [(c, m) for c, m in [(p["code"], p["message"]) for p in got]])
        self.assertTrue(any(p["code"] == "wrong_field_type" and "response_deadline" in p["message"] for p in got))
        self.assertTrue(any(p["code"] == "wrong_field_type" and "allowance_pct" in p["message"] for p in got))       # a bool is not a number
        self.assertTrue(any("one of demand_kva or demand" in p["message"] for p in got))
        self.assertTrue(all(p["i18n"]["es"]["message"] for p in got))

    def test_a_complete_rfq_and_transformer_have_no_problems(self):
        ok = {"rfq": {"suppliers": ["A"], "currency": "ARS", "response_deadline": "2026-12-31", "delivery_site": "Obra", "validity_days": 30},
              "transformer": {"demand": "board", "reserve_pct": 20, "secondary_v": 400}, "boq": {"allowance_pct": 0}, "drawings": {"paper_scale": 50, "date": "2026-11-29"}}
        self.assertEqual(G.check(ok), [])

    def test_the_sections_whose_keys_were_read_from_the_code_check_required_fields(self):
        """SIM-05: lightning needs its nine data (no default), earthing its soil and electrodes, the PV feeders their phases and length."""
        got = {(p["code"], p["message"].split(":")[0]) for p in G.check({"lightning": {"length_m": 20, "width_m": 10}, "earthing": {"electrodes": []}, "pv_feeders": {"phases": 3}})}
        self.assertIn(("missing_field", "engine_inputs.lightning.height_m"), got)
        self.assertIn(("missing_field", "engine_inputs.lightning.consequences"), got)
        self.assertIn(("missing_field", "engine_inputs.earthing.soil_resistivity_ohm_m"), got)
        self.assertIn(("missing_field", "engine_inputs.pv_feeders.length_m"), got)
        self.assertEqual(G.check({"reactive": {"target_fp": 0.95}, "panel_thermal": {"p_admissible_w": 500}, "backup": {"ups": {"loads": ["A"], "autonomy_min": 10}}}), [])

    def test_a_closed_section_names_an_unknown_key_and_an_open_one_does_not(self):
        got = G.check({"icc_decay": {"peak": {"r_ohm": 0.01, "x_ohm": 0.02}, "generater": {}}, "backup": {"genset": {"loads": ["A"]}, "other": 1}})
        self.assertEqual([(p["code"], p["section"]) for p in got], [("unknown_field", "icc_decay")])
        self.assertIn("generater", got[0]["message"])

    def test_the_schema_of_a_section_that_is_an_engine_input_gives_its_structure_only(self):
        from epc_platform import api
        data = api.engine_inputs_guide("receptacles")["data"]
        self.assertTrue(data["section"]["section_is_engine_input"])
        fields = {f["name"]: f for f in data["engine_schema_fields"]}
        self.assertTrue(fields["rooms"]["required"])
        self.assertNotIn("engine_schema_fields", api.engine_inputs_guide("rfq")["data"])          # the rfq section is not the whole input of the engine

    def test_circuits_entries_extra_circuit_rows_criteria_and_pv_follow_the_stage_code(self):
        """SIM-21: the keys come from `mappings.OVERRIDE_KEYS`, the `tag` the rows need, the design-criteria catalogue and the keys of `pv_stage.KEYS`."""
        from disciplines.electrical_lv.stages import mappings, pv_stage
        by_id = {s["id"]: s for s in G.sections()}
        self.assertEqual(by_id["circuits"]["entry_keys"], list(mappings.OVERRIDE_KEYS))
        self.assertEqual(sorted(f["name"] for f in by_id["pv"]["fields"]), sorted(pv_stage.KEYS))
        self.assertEqual({f["name"] for f in by_id["pv"]["fields"] if f["required"]}, {"document"})
        good = G.check({"circuits": {"M-01": {"topology": "dol", "fp": 0.85}}, "extra_circuits": [{"tag": "X"}], "pv": {"document": {}}})
        self.assertEqual(good, [])
        bad = G.check({"circuits": {"M-01": {"topolgy": "dol"}}, "extra_circuits": [{"description": "no tag"}], "criteria": {"no_such_criterion": 1}, "pv": {"options": {}, "lauout": {}}})
        got = {(p["code"], p["section"]) for p in bad}
        self.assertEqual(got, {("unknown_field", "circuits"), ("missing_field", "extra_circuits"), ("unknown_field", "criteria"), ("missing_field", "pv"), ("unknown_field", "pv")})

    def test_a_real_criterion_id_is_accepted(self):
        ids = G._criteria_ids("config/normative/AR/electrical/aea90364/design-criteria.json")
        self.assertTrue(ids)
        self.assertEqual(G.check({"criteria": {ids[0]: 1}}), [])

    def test_the_api_and_the_mcp_tool_give_the_same_answer(self):
        from pathlib import Path as P
        from epc_mcp.registry import Context
        from epc_mcp.tools import build_registry
        from epc_platform import api
        ctx = Context(projects_root=P("."), profile="readonly")
        registry = build_registry()
        direct = api.engine_inputs_guide("receptacles")
        self.assertEqual(registry.call("epc_engine_inputs_guide", {"section": "receptacles"}, ctx)["data"], direct["data"])
        given = {"hvaq": {"a": 1}}
        via_tool = registry.call("epc_engine_inputs_guide", {"engine_inputs": given}, ctx)
        self.assertEqual(via_tool["data"]["problems"][0]["code"], "unknown_section")
        self.assertEqual(via_tool["warnings"], api.engine_inputs_guide(None, given)["warnings"])
        self.assertEqual(api.engine_inputs_guide("nope")["error"]["code"], "unknown_section")

    def test_the_catalogue_is_valid_json_in_lf(self):
        raw = G.CATALOGUE.read_bytes()
        self.assertNotIn(b"\r", raw)
        self.assertEqual(json.loads(raw)["schema_version"], 1)


if __name__ == "__main__":
    unittest.main()
