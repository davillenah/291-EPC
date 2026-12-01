"""The Discovery data assets of Phase 1 preparation (DSC-01 to DSC-05): schemas, vocabulary, fact catalogue, thresholds, rule base, study and deliverable catalogues and the scenario library.

These tests check the assets against their schemas and against each other (every reference resolves, no cycle, one owner per key, study and calculation kept apart, every
text in English and Spanish, nothing approved by an agent). They do not run the reasoning function (DSC-06) and do not touch any production code.
"""
import json
import re
import unittest
from pathlib import Path

import jsonschema

REPO = Path(__file__).resolve().parents[3]
DIR = REPO / "harness" / "config" / "discovery"
SCHEMA = DIR / "schema"
SCHEMAS = ("vocabulary", "fact", "fact_catalogue", "thresholds", "rules", "studies", "deliverables", "intake_sets", "result", "scenario")
FILES = {"vocabulary": "vocabulary", "fact_catalogue": "fact_catalogue", "thresholds": "thresholds", "rules": "rules", "studies": "studies", "deliverables": "deliverables"}
EXTERNAL = ("utility", "vendor")
FOLDER_OF_CLASS = {"discovery": "02_discovery", "study": "03_studies", "calculation": "04_calculations", "model": "06_models"}


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def schema(name):
    return load(SCHEMA / f"{name}.schema.json")


def validate(instance, name):
    jsonschema.Draft202012Validator(schema(name)).validate(instance)


def walk(node):
    """Every dict and list inside a JSON value."""
    yield node
    if isinstance(node, dict):
        for v in node.values():
            yield from walk(v)
    elif isinstance(node, list):
        for v in node:
            yield from walk(v)


class Loaded:
    """The loaded assets (a mixin, so that every test class loads them once and no test runs twice)."""

    @classmethod
    def setUpClass(cls):
        cls.data = {n: load(DIR / f"{f}.json") for n, f in FILES.items()}
        cls.vocab = cls.data["vocabulary"]
        cls.disciplines = {d["id"] for d in cls.vocab["disciplines"]}
        cls.suppliers = {s["id"] for s in cls.vocab["suppliers"]}
        cls.catalogue = {e["key"]: e for e in cls.data["fact_catalogue"]["entries"]}
        cls.thresholds = {t["id"] for t in cls.data["thresholds"]["entries"]}
        cls.rules = cls.data["rules"]["entries"]
        cls.studies = {s["id"]: s for s in cls.data["studies"]["entries"]}
        cls.deliverables = cls.data["deliverables"]["entries"]
        cls.scenarios = [load(p) for p in sorted((DIR / "scenarios").glob("sc_*.json"))]


class Assets(Loaded, unittest.TestCase):
    def test_every_schema_is_a_valid_schema(self):
        for name in SCHEMAS:
            with self.subTest(schema=name):
                jsonschema.Draft202012Validator.check_schema(schema(name))

    def test_every_data_file_validates_against_its_schema(self):
        for name in FILES:
            with self.subTest(file=name):
                validate(self.data[name], name)

    def test_every_scenario_validates_and_the_library_has_six(self):
        self.assertEqual([s["id"] for s in self.scenarios], [f"sc_0{i}" for i in range(1, 7)])
        for s in self.scenarios:
            with self.subTest(scenario=s["id"]):
                validate(s, "scenario")

    def test_the_vocabulary_has_unique_ids_and_codes(self):
        ids = [d["id"] for d in self.vocab["disciplines"]]
        codes = [d["code"] for d in self.vocab["disciplines"]]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(len(codes), len(set(codes)))
        self.assertEqual(len(self.suppliers), len(self.vocab["suppliers"]))


class Catalogue(Loaded, unittest.TestCase):
    def test_keys_are_unique(self):
        keys = [e["key"] for e in self.data["fact_catalogue"]["entries"]]
        self.assertEqual(len(keys), len(set(keys)))

    def test_every_key_has_one_owner_a_known_supplier_and_known_users(self):
        for k, e in self.catalogue.items():
            with self.subTest(key=k):
                self.assertIn(e["owner_discipline"], self.disciplines)
                self.assertIn(e["supplier"], self.suppliers)
                self.assertTrue(set(e["used_by"]) <= self.disciplines)

    def test_an_external_source_has_a_custodian(self):
        for k, e in self.catalogue.items():
            if e["supplier"] in EXTERNAL:
                with self.subTest(key=k):
                    self.assertIn("custodian", e)

    def test_pairs_name_each_other(self):
        for k, e in self.catalogue.items():
            if "pair" in e:
                with self.subTest(key=k):
                    self.assertEqual(self.catalogue[e["pair"]]["pair"], k)

    def test_the_interface_flag_matches_the_users(self):
        for k, e in self.catalogue.items():
            with self.subTest(key=k):
                self.assertEqual(bool(e.get("interface")), any(u != e["owner_discipline"] for u in e["used_by"]))

    def test_a_unit_only_on_a_scalar(self):
        for k, e in self.catalogue.items():
            if "unit" in e:
                with self.subTest(key=k):
                    self.assertEqual(e["kind"], "scalar")

    def test_texts_exist_in_both_languages_and_differ(self):
        for k, e in self.catalogue.items():
            with self.subTest(key=k):
                self.assertNotEqual(e["label"]["en"], e["label"]["es"])
                self.assertNotEqual(e["question"]["en"], e["question"]["es"])


class Rules(Loaded, unittest.TestCase):
    def keys_in(self, rule):
        found = []
        for node in walk([rule["when"], rule["then"]]):
            if isinstance(node, dict):
                found += [node[k] for k in ("fact",) if k in node]
        return found

    def test_ids_are_unique(self):
        ids = [r["id"] for r in self.rules]
        self.assertEqual(len(ids), len(set(ids)))

    def test_every_fact_key_resolves(self):
        for r in self.rules:
            for k in self.keys_in(r):
                with self.subTest(rule=r["id"], key=k):
                    self.assertIn(k, self.catalogue)

    def test_every_discipline_threshold_and_study_resolves(self):
        gates = {a["gate"] for r in self.rules for a in r["then"] if "gate" in a}
        for r in self.rules:
            for node in walk([r["when"], r["then"]]):
                if not isinstance(node, dict):
                    continue
                with self.subTest(rule=r["id"]):
                    if "discipline" in node:
                        self.assertIn(node["discipline"], self.disciplines)
                    for t in (node.get("above"), node.get("below")):
                        if t:
                            self.assertIn(t, self.thresholds)
                    if "study" in node:
                        self.assertIn(node["study"], self.studies)
        for s in self.studies.values():
            if s.get("gate"):
                self.assertIn(s["gate"], gates)

    def test_a_condition_never_carries_a_number(self):
        for r in self.rules:
            for node in walk(r["when"]):
                if isinstance(node, dict) and "equals" in node:
                    with self.subTest(rule=r["id"]):
                        self.assertFalse(isinstance(node["equals"], (int, float)) and not isinstance(node["equals"], bool))

    def test_no_rule_is_approved_by_an_agent(self):
        for r in self.rules:
            self.assertEqual(r["review"]["status"], "pending_review", r["id"])

    def test_texts_in_both_languages(self):
        for r in self.rules:
            with self.subTest(rule=r["id"]):
                self.assertNotEqual(r["reason"]["en"], r["reason"]["es"])

    def test_every_rule_that_activates_a_study_names_it_in_the_catalogue(self):
        for r in self.rules:
            for a in r["then"]:
                if a["do"] == "require_study":
                    self.assertIn(r["id"], self.studies[a["study"]].get("activated_by_rules", []), r["id"])


class Thresholds(Loaded, unittest.TestCase):
    def test_every_threshold_waits_for_the_owner(self):
        for t in self.data["thresholds"]["entries"]:
            with self.subTest(threshold=t["id"]):
                self.assertEqual(t["value_status"], "owner_pending")
                self.assertNotIn("value", t)

    def test_the_schema_refuses_a_set_threshold_without_a_value(self):
        bad = {"schema_version": 1, "kind": "thresholds", "entries": [dict(self.data["thresholds"]["entries"][0], value_status="set")]}
        with self.assertRaises(jsonschema.ValidationError):
            validate(bad, "thresholds")


class StudiesAndDeliverables(Loaded, unittest.TestCase):
    def test_ids_are_unique_and_references_resolve(self):
        self.assertEqual(len(self.studies), len(self.data["studies"]["entries"]))
        for s in self.studies.values():
            with self.subTest(study=s["id"]):
                self.assertIn(s["discipline"], self.disciplines)
                self.assertTrue(set(s["depends_on"]) <= set(self.studies))
                for n in s["requires"]:
                    self.assertIn(n["fact"], self.catalogue)
                for k in s["produces"]:
                    self.assertIn(k, self.catalogue)

    def test_dependencies_have_no_cycle(self):
        state = {}

        def visit(i, trail):
            self.assertNotIn(i, trail, f"cycle through {i}")
            if state.get(i):
                return
            for d in self.studies[i]["depends_on"]:
                visit(d, trail + [i])
            state[i] = True

        for i in self.studies:
            visit(i, [])

    def test_every_study_is_used(self):
        used = {a["study"] for r in self.rules for a in r["then"] if "study" in a}
        used |= {d for s in self.studies.values() for d in s["depends_on"]}
        used |= {p for d in self.deliverables for p in d["produced_by"]}
        self.assertEqual(sorted(set(self.studies) - used), [])

    def test_a_study_answers_a_question_and_a_calculation_gives_numbers(self):
        by_id = {d["id"]: d for d in self.deliverables}
        self.assertEqual(len(by_id), len(self.deliverables))
        for d in self.deliverables:
            for p in d["produced_by"]:
                if p in self.studies:
                    with self.subTest(deliverable=d["id"], source=p):
                        if d["document_class"] == "calculation":
                            self.assertEqual(self.studies[p]["class"], "calculation")
                        if d["document_class"] == "study":
                            self.assertEqual(self.studies[p]["class"], "study")

    def test_deliverables_are_in_the_folder_of_their_class(self):
        phases = {p["id"] for p in self.vocab["phases"]}
        for d in self.deliverables:
            with self.subTest(deliverable=d["id"]):
                self.assertIn(d["phase"], phases)
                if d["document_class"] in FOLDER_OF_CLASS:
                    self.assertEqual(d["folder"], FOLDER_OF_CLASS[d["document_class"]])
                for p in d["produced_by"]:
                    self.assertTrue(p == "discovery" or p in self.studies, p)

    def test_texts_in_both_languages(self):
        for e in list(self.studies.values()) + self.deliverables:
            with self.subTest(item=e["id"]):
                self.assertNotEqual(e["title"]["en"], e["title"]["es"])


class Scenarios(Loaded, unittest.TestCase):
    def test_every_fact_and_expected_key_exists_in_the_catalogue(self):
        for s in self.scenarios:
            keys = [f["key"] for f in s["facts"]] + s["expected"]["blocking_facts"] + s["expected"].get("refinable_facts", [])
            for k in keys:
                with self.subTest(scenario=s["id"], key=k):
                    self.assertIn(k, self.catalogue)

    def test_disciplines_gates_and_chains_resolve(self):
        gates = {a["gate"] for r in self.rules for a in r["then"] if "gate" in a}
        for s in self.scenarios:
            e = s["expected"]
            with self.subTest(scenario=s["id"]):
                self.assertTrue(set(e["disciplines"]) <= self.disciplines)
                self.assertTrue(set(e["readiness"]) <= self.disciplines)
                self.assertTrue(set(e.get("gates", [])) <= gates)
                for chain in e.get("chains", []):
                    self.assertTrue(set(chain) <= set(self.studies))

    def test_a_chain_follows_the_dependencies_of_the_catalogue(self):
        def reaches(a, b):
            return a in self.studies[b]["depends_on"] or any(reaches(a, d) for d in self.studies[b]["depends_on"])

        for s in self.scenarios:
            for chain in s["expected"].get("chains", []):
                for a, b in zip(chain, chain[1:]):
                    with self.subTest(scenario=s["id"], pair=f"{a} -> {b}"):
                        self.assertTrue(reaches(a, b))

    def test_the_expected_classification_is_given_by_a_rule(self):
        labels = {a["label"] for r in self.rules if r["group"] == "classification" for a in r["then"]}
        for s in self.scenarios:
            self.assertIn(s["expected"]["classification"], labels, s["id"])

    def test_a_ready_discipline_has_no_blocking_fact_of_its_own(self):
        for s in self.scenarios:
            blocking = set(s["expected"]["blocking_facts"])
            for d, state in s["expected"]["readiness"].items():
                if state == "ready":
                    with self.subTest(scenario=s["id"], discipline=d):
                        self.assertFalse([k for k in blocking if self.catalogue[k]["owner_discipline"] == d])

    def test_no_real_client_identifier_in_any_asset(self):
        forbidden = re.compile(r"\b(Ford|Pacheco|Furlong|Wanbang|Star ?Charge|ACME)\b", re.I)
        for path in [*DIR.glob("*.json"), *(DIR / "scenarios").glob("*.json"), *SCHEMA.glob("*.json")]:
            with self.subTest(file=path.name):
                self.assertIsNone(forbidden.search(path.read_text(encoding="utf-8")))


class FactSchema(Loaded, unittest.TestCase):
    base = {"fact_id": "F-0001", "version": 1, "key": "structure.length", "status": "given", "review": "unreviewed", "value": 134, "source": {"file_id": "file-1"}}

    def test_good_rows_validate(self):
        good = [self.base,
                {"fact_id": "F-0002", "version": 1, "key": "structure.member_size", "status": "unknown", "review": "unreviewed"},
                {"fact_id": "F-0003", "version": 1, "key": "pv.energy_yield", "status": "derived", "review": "reviewed", "value": 1500, "source": {"run_id": "run-1"}},
                {"fact_id": "F-0004", "version": 2, "key": "structure.condition", "status": "measured", "review": "reviewed", "value": "corrosion", "source": {"method": "visual survey"}},
                {"fact_id": "F-0005", "version": 1, "key": "pv.shading_loss", "status": "not_applicable", "review": "reviewed", "reason": "flat site"}]
        for row in good:
            with self.subTest(row=row["fact_id"]):
                validate(row, "fact")

    def test_bad_rows_are_refused(self):
        bad = [dict(self.base, status="unknown"),
               {k: v for k, v in self.base.items() if k != "value"},
               {k: v for k, v in self.base.items() if k != "source"},
               dict(self.base, status="derived", source={"file_id": "x"}),
               dict(self.base, status="decided"),
               dict(self.base, status="assumed"),
               dict(self.base, status="not_applicable", value=None),
               dict(self.base, status="maybe"),
               dict(self.base, version=0),
               dict(self.base, fact_id="1")]
        for i, row in enumerate(bad):
            with self.subTest(case=i), self.assertRaises(jsonschema.ValidationError):
                validate(row, "fact")


if __name__ == "__main__":
    unittest.main()
