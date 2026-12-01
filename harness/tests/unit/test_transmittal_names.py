"""The names of the drawing files of a transmittal (PVW-110): the formats of one drawing do not collide, a lone stem keeps its name, and the SolidCraft command script is a supporting file."""
import unittest

from disciplines.electrical_lv import manifest
from disciplines.electrical_lv.stages import package_stage as P


def entry(name, path):
    return {"name": name, "title": name, "code": None, "path": path, "sha256": "0" * 64}


class DrawingNamesTests(unittest.TestCase):
    def test_the_three_formats_of_one_3d_model_get_three_names(self):
        paths = ["B_pv_model_3d.dxf", "B_pv_model_3d.sc", "B_pv_model_3d.step"]
        names = P.drawing_names(paths)
        self.assertEqual(sorted(names.values()), ["B_pv_model_3d_dxf", "B_pv_model_3d_sc", "B_pv_model_3d_step"])

    def test_a_lone_stem_keeps_its_name_so_existing_transmittals_do_not_change(self):
        names = P.drawing_names(["SLD_B.dxf", "B_pv_layout_sheet.dxf", "B_pv_model_3d.dxf", "B_pv_model_3d.step"])
        self.assertEqual(names["SLD_B.dxf"], "SLD_B")
        self.assertEqual(names["B_pv_layout_sheet.dxf"], "B_pv_layout_sheet")
        self.assertEqual(names["B_pv_model_3d.dxf"], "B_pv_model_3d_dxf")

    def test_the_manifest_takes_the_names_that_used_to_collide(self):
        paths = ["B_pv_model_3d.dxf", "B_pv_model_3d.sc", "B_pv_model_3d.step"]
        with self.assertRaises(manifest.ManifestError):                                             # the old naming (the stem) still stops, as it should
            manifest.files_of([entry(P.Path(p).stem, p) for p in paths])
        names = P.drawing_names(paths)
        self.assertEqual(len(manifest.files_of([entry(names[p], p) for p in paths])), 3)

    def test_the_command_script_of_the_solidcraft_model_is_an_internal_file(self):
        self.assertTrue("B_pv_model_3d_solidcraft.json".endswith(P.INTERNAL_SUFFIXES))
        self.assertTrue(all(s in P.DRAWING_SUFFIXES for s in P.INTERNAL_SUFFIXES))                 # it is still collected into the package: the person may need it to run SolidCraft


if __name__ == "__main__":
    unittest.main()
