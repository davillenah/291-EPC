"""The trace index of the PV memorandum (PVW-101): from each calculation to its support and back, in both languages, with nothing invented where nothing is linked."""
import unittest

from epc_report.pv import evidence_section as E

CAT = {
    "C-16": {"name": {"en": "DC string cable", "es": "Cable de strings de CC"}, "norm": ["pv.dc_cable."], "sources": [{"en": "Module data sheet", "es": "Hoja de datos del módulo"}],
             "drawings": ["pv_cabling_sheet"], "assumptions": ["dc_cable/"], "evidence": []},
    "C-17": {"name": {"en": "String fuse", "es": "Fusible de string"}, "norm": ["pv.dc_protection."], "sources": [{"en": "Module data sheet", "es": "Hoja de datos del módulo"}],
             "drawings": [], "assumptions": ["dc_fuse/"], "evidence": []},
}
TRACE = {"catalogue": CAT,
         "norm_records": [{"id": "pv.dc_cable.ampacity.single_on_surface", "title": {"en": "Ampacity of the DC cable", "es": "Ampacidad del cable de CC"}, "status": "pending"},
                          {"id": "pv.dc_cable.drop.max_pct", "title": {"en": "Maximum drop", "es": "Caída máxima"}, "status": "pending"},
                          {"id": "pv.dc_protection.fuse.lower_factor_iec", "title": {"en": "Fuse lower factor", "es": "Factor inferior del fusible"}, "status": "pending"},
                          {"id": "pv.earthing.bonding.copper_min", "title": {"en": "Bonding", "es": "Equipotencialidad"}, "status": "pending"}],
         "findings": [{"id": "F-0007", "field": "dc_cable/A1", "value": {"en": "Array A1: 6 mm2 copper", "es": "Arreglo A1: 6 mm2 de cobre"}}, {"id": "F-0008", "field": "dc_fuse/A1", "value": "no fuse needed"},
                      {"id": "F-0009", "field": "weather/source", "value": "PVGIS"}],
         "drawings": [{"name": "TGBT_pv_cabling_sheet", "title": {"en": "PV cabling plan", "es": "Plano de cableado FV"}}, {"name": "TGBT_pv_layout_sheet", "title": {"en": "PV layout", "es": "Implantación FV"}}]}


def text(blocks):
    return str(blocks)


class Links(unittest.TestCase):
    def test_each_calculation_gets_the_codes_of_what_it_rests_on(self):
        got = E.links(["C-16", "C-17"], TRACE)["calc"]
        self.assertEqual(got["C-16"]["N"], ["N-01", "N-02"])                       # both dc_cable records, in id order
        self.assertEqual(got["C-16"]["D"], ["D-01"])
        self.assertEqual(got["C-16"]["A"], ["A-01"])
        self.assertEqual(got["C-17"]["N"], ["N-03"])
        self.assertEqual(got["C-17"]["S"], got["C-16"]["S"])                       # one source shared by two calculations has one code

    def test_the_two_tables_are_the_same_graph_seen_from_both_ends(self):
        got = E.links(["C-16", "C-17"], TRACE)
        for cid, row in got["calc"].items():                                       # forward: every code of a calculation lists it in its `used by`
            for kind in ("N", "S", "D", "A"):
                for code in row[kind]:
                    self.assertIn(cid, got["items"][code]["used_by"])
        for code, item in got["items"].items():                                    # backward: every calculation of an item has the item in its row
            for cid in item["used_by"]:
                self.assertIn(code, got["calc"][cid][item["kind"]])
        self.assertEqual(got["items"]["S-01"]["used_by"], ["C-16", "C-17"])


class Blocks(unittest.TestCase):
    def test_without_trace_data_nothing_is_written(self):
        self.assertEqual(E.blocks(["C-16"], None), [])
        self.assertEqual(E.blocks(["C-99"], TRACE), [])                            # a calculation the catalogue does not know

    def test_both_languages_and_both_tables(self):
        en, es = text(E.blocks(["C-16", "C-17"], TRACE, "en")), text(E.blocks(["C-16", "C-17"], TRACE, "es"))
        for s in ("Trace index", "From each calculation to its support", "From each item to the calculations that use it", "N-01", "pv.dc_cable.ampacity.single_on_surface", "pending review", "PV cabling plan", "C-16, C-17"):
            self.assertIn(s, en, s)
        for s in ("Índice de trazabilidad", "De cada cálculo a su respaldo", "Ampacidad del cable de CC", "pendiente de revisión", "Plano de cableado FV"):
            self.assertIn(s, es, s)

    def test_what_is_not_linked_is_said_never_filled(self):
        en = text(E.blocks(["C-16"], TRACE, "en"))
        self.assertIn("nothing is linked yet", en)                                 # the dash is explained
        self.assertIn("PVW-92", en)                                                # no evidence item of the client
        sparse = dict(TRACE, drawings=[], findings=[])
        self.assertIn("'—'", text(E.blocks(["C-16"], sparse, "en")))               # an empty cell is a dash, never a made-up entry

    def test_a_run_of_consecutive_codes_is_written_as_a_range(self):
        self.assertEqual(E._runs(["N-01", "N-02", "N-03", "N-04"], "to"), "N-01 to N-04")
        self.assertEqual(E._runs(["N-01", "N-02", "N-05"], "to"), "N-01, N-02, N-05")
        self.assertEqual(E._runs(["N-01", "N-03", "N-04", "N-05"], "a"), "N-01, N-03 a N-05")

    def test_the_inputs_are_not_changed(self):
        import copy
        before = copy.deepcopy(TRACE)
        E.blocks(["C-16", "C-17"], TRACE, "es")
        self.assertEqual(TRACE, before)


class Combined(unittest.TestCase):
    def test_one_view_of_the_package_with_codes_shared_across_documents(self):
        cat = {"C-05": {"name": {"en": "Series", "es": "Serie"}, "norm": ["x.rule"], "sources": [{"en": "Data sheet", "es": "Hoja"}], "drawings": [], "assumptions": [], "evidence": []},
               "W-01": {"name": {"en": "Pressure", "es": "Presión"}, "norm": ["x.rule"], "sources": [{"en": "Data sheet", "es": "Hoja"}], "drawings": [], "assumptions": [], "evidence": []}}
        trace = {"catalogue": cat, "norm_records": [{"id": "x.rule", "title": {"en": "A rule", "es": "Una regla"}, "status": "pending"}], "findings": [], "drawings": []}
        parts = [({"en": "PV memorandum", "es": "Memoria FV"}, ["C-05"]), ({"en": "Wind memorandum", "es": "Memoria de viento"}, ["W-01"])]
        c = E.combined(parts, trace, "en")
        self.assertEqual([r[1] for r in c["forward"]], ["PV memorandum", "Wind memorandum"])
        self.assertEqual({r[2] for r in c["forward"]}, {"N-01"})                       # one code for the record both documents use
        self.assertEqual(c["backward"][0][2], "C-05, W-01")                              # and it lists the calculations of both
        self.assertEqual(E.combined(parts, trace, "es")["forward"][1][1], "Memoria de viento")
        self.assertEqual(E.combined(parts, {}, "en"), {})
        self.assertEqual(E.combined([({"en": "x", "es": "x"}, ["Z-99"])], trace, "en"), {})


if __name__ == "__main__":
    unittest.main()
