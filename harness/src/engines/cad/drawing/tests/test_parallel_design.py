"""DRW-02 (a), the dynamic test: the same inputs drawn at the same time, in threads and in processes, give the same bytes as drawn one after the other.

`test_drawing_purity` counts, statically, the uses of the environment, folders, processes, temporary files and the clock in the drawing engines. This test looks at what the
count cannot: whether two drawings at once disturb each other. The date of the drawing is pinned (`drawing_date`), so the files of one input are byte-identical (see
`test_deterministic_design`); any difference below is shared state. The files are compared without the `.json` summary (it carries the output folder).
"""
import concurrent.futures
import json
import multiprocessing
import tempfile
import unittest
from pathlib import Path

from epc_drawing import board_design as B

DATA = {"board": {"name": "TGBT-01", "voltage_v": 380, "system": "TN-S", "icc_ka": 25, "fp_default": 0.85, "frequency_hz": 50, "project": "P", "feeder_length_m": 20},
        "circuits": [{"tag": "C-01", "description": "ALIMENTADOR", "load": 100, "unit": "A", "topology": "single", "phase": "3F", "length_m": 60, "kind": "mccb"},
                     {"tag": "M-01", "description": "BOMBA", "load": 15, "unit": "kW", "topology": "dol_ol", "phase": "3F", "length_m": 80, "fp": 0.85, "efficiency": 0.9}],
        "titleblock": {"company": "ACME", "client": "CLIENTE", "drawn_by": "D. Proyecta"}}
DAY = "2026-03-04"
DIAGRAMS = ("sld", "mld")


def draw_into(folder):
    """One complete drawing of the board in `folder`; returns {relative path: bytes} of its drawings and documents (a module-level function: processes can run it)."""
    summary = B.design(json.loads(json.dumps(DATA)), Path(folder), "T1", None, None, 18, DIAGRAMS, DAY)
    assert summary["ok"], summary["error"]
    return {p.relative_to(folder).as_posix(): p.read_bytes() for p in sorted(Path(folder).rglob("*")) if p.is_file() and p.suffix in (".dxf", ".svg", ".md")}


def draw_in_new_folder(_):
    with tempfile.TemporaryDirectory() as d:
        return draw_into(d)


class ParallelDrawing(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.reference = draw_in_new_folder(0)

    def test_the_reference_has_the_drawings_of_both_diagrams(self):
        names = " ".join(self.reference)
        self.assertIn("SLD_T1.dxf", names)
        self.assertIn("MLD_T1.dxf", names)

    def test_drawings_in_threads_at_the_same_time_give_the_same_bytes(self):
        with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
            results = list(pool.map(draw_in_new_folder, range(3)))
        for i, got in enumerate(results):
            with self.subTest(thread=i):
                self.assertEqual(sorted(got), sorted(self.reference))
                self.assertEqual({k: v for k, v in got.items() if v != self.reference[k]}, {})

    def test_drawings_in_processes_at_the_same_time_give_the_same_bytes(self):
        with concurrent.futures.ProcessPoolExecutor(max_workers=2, mp_context=multiprocessing.get_context("spawn")) as pool:
            results = list(pool.map(draw_in_new_folder, range(2)))
        for i, got in enumerate(results):
            with self.subTest(process=i):
                self.assertEqual(sorted(got), sorted(self.reference))
                self.assertEqual([k for k, v in got.items() if v != self.reference[k]], [])


if __name__ == "__main__":
    unittest.main()
