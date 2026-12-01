"""PV-17: the minimum section of the frame bonding conductor. Research-Derived, Pending Verification (data/earthing_reference.json); the tests check the lookup, the refusal and the notes."""
import unittest

import epc_pv
from epc_pv import PvError, bonding_conductor


class Bonding(unittest.TestCase):
    def test_the_minimum_by_material_without_lightning_protection(self):
        self.assertEqual([bonding_conductor(m)["min_mm2"] for m in ("copper", "aluminium", "steel")], [6.0, 16.0, 50.0])

    def test_lightning_protection_raises_copper_and_aluminium_and_leaves_steel_unsized(self):
        self.assertEqual(bonding_conductor("copper", True)["min_mm2"], 16.0)
        self.assertEqual(bonding_conductor("aluminium", True)["min_mm2"], 25.0)
        steel = bonding_conductor("steel", True)
        self.assertIsNone(steel["min_mm2"])
        self.assertTrue(steel["message"]["en"] and steel["message"]["es"])

    def test_the_result_is_labelled_pending_and_says_what_was_not_confirmed(self):
        got = bonding_conductor()
        self.assertEqual((got["label"], got["status"]), ("Research-Derived, Pending Verification", "pending review"))
        self.assertTrue(any("4 mm2" in r for r in got["reasons"]) and any("not confirmed" in r for r in got["reasons"]))

    def test_bad_inputs_are_refused_in_both_languages(self):
        for args in (("wood", False), ("copper", "yes"), ("copper", None)):
            with self.subTest(args=args), self.assertRaises(PvError) as ctx:
                bonding_conductor(*args)
            self.assertTrue(ctx.exception.en and ctx.exception.es)


class Reference(unittest.TestCase):
    def test_the_reference_keeps_the_conflicting_reading_and_the_doubts(self):
        ref = epc_pv.earthing_reference()
        self.assertEqual(ref["bonding_conductor"]["conflicting_reading"]["copper_mm2"], 4.0)
        self.assertTrue(ref["sources"] and ref["doubts"])

    def test_the_notes_are_in_both_languages(self):
        notes = {n["id"]: n for n in epc_pv.earthing_notes()}
        self.assertEqual(sorted(notes), ["dc_functional_earth", "frame_bonding"])
        for n in notes.values():
            self.assertTrue(n["en"] and n["es"] and n["source"])


if __name__ == "__main__":
    unittest.main()
