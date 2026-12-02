"""ADR-0054, tranche 1: the design basis of a project of the new flow (the profile carries a `definition` section) and of one that is not (nothing changes)."""
import copy
import unittest

import epc_design_basis
from epc_design_basis import build_design_basis_document, design_basis_to_text
from epc_design_basis.errors import DesignBasisError

from test_design_basis import items, profile


def new_flow(unknown=("supply.earthing_system", "supply.short_circuit_level")):
    p = profile()
    for path in unknown:
        p["supply"].pop(path.split(".")[1], None)
    p["definition"] = {"flow": "definition", "connection_type": "grid_tied", "unknown": list(unknown), "not_applicable": ["criteria.exceptions"],
                       "structural_intent": {"scope": "analysis_only", "inputs_by": ["client"], "approver": ["external_structural_engineer"]}}
    return p


class DefinitionSectionTests(unittest.TestCase):
    def test_a_project_that_is_not_of_the_new_flow_has_no_definition_section(self):
        doc = build_design_basis_document(profile())
        self.assertNotIn("definition", [s["id"] for s in doc["sections"]])

    def test_the_section_lists_the_connection_type_the_unknowns_and_the_structural_intent(self):
        doc = build_design_basis_document(new_flow())
        self.assertEqual([s["id"] for s in doc["sections"]][:3], ["identification", "supply", "definition"])
        section = items(doc, "definition")
        self.assertEqual(section["connection_type"]["value"], "grid_tied")
        self.assertEqual(section["unknown_fields"]["value"], ["supply.earthing_system", "supply.short_circuit_level"])
        self.assertEqual(section["not_applicable_fields"]["value"], ["criteria.exceptions"])
        self.assertEqual((section["structural_scope"]["value"], section["structural_approver"]["value"]), ("analysis_only", ["external_structural_engineer"]))

    def test_an_unknown_d24_field_is_not_a_missing_one_and_gets_no_value(self):
        doc = build_design_basis_document(new_flow())
        supply = items(doc, "supply")
        self.assertIsNone(supply["earthing_system"]["value"])
        self.assertIsNone(supply["short_circuit_level"]["value"])
        self.assertFalse([i for i in doc["issues"] if "origin is missing" in i])

    def test_a_missing_d24_field_that_is_not_marked_is_still_refused(self):
        p = profile()
        p["supply"].pop("earthing_system")
        with self.assertRaises(DesignBasisError):
            build_design_basis_document(p)
        p["definition"] = {"flow": "definition", "unknown": ["supply.short_circuit_level"]}          # marking another field does not excuse this one
        with self.assertRaises(DesignBasisError):
            build_design_basis_document(p)

    def test_an_off_grid_plant_does_not_need_the_grid_supply_data_but_a_grid_tied_one_does(self):
        for connection, fails in (("off_grid", False), ("grid_tied", True), ("hybrid", True)):
            with self.subTest(connection=connection):
                p = profile()
                p["supply"].pop("earthing_system")
                p["supply"].pop("short_circuit_level")
                p["definition"] = {"flow": "definition", "connection_type": connection}
                if fails:
                    with self.assertRaises(DesignBasisError):
                        build_design_basis_document(p)
                else:
                    self.assertEqual(items(build_design_basis_document(p), "definition")["connection_type"]["value"], "off_grid")

    def test_the_spanish_text_names_the_section_and_its_items(self):
        text = design_basis_to_text(build_design_basis_document(new_flow()))
        for word in ("Definicion del proyecto", "Tipo de conexion", "Datos marcados como desconocidos", "Alcance estructural"):
            self.assertIn(word, text)

    def test_the_input_profile_is_not_changed(self):
        p = new_flow()
        before = copy.deepcopy(p)
        build_design_basis_document(p)
        self.assertEqual(p, before)


if __name__ == "__main__":
    unittest.main()
