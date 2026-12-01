"""The registry hash of a folder does not depend on the operating system: files are taken in a case-sensitive order (a Windows `Path` sorts by lower case, a Linux one does not, and the same folder gave two hashes)."""
import hashlib
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import epc_build  # noqa: E402


def expected(files):
    """The hash written by hand: names and bytes in the order a Linux machine gives (by the parts of the relative path, upper case before lower case)."""
    h = hashlib.sha256()
    for rel, data in sorted(files.items(), key=lambda kv: tuple(kv[0].split("/"))):
        h.update(rel.encode())
        h.update(data)
    return h.hexdigest()[:16]


class TreeHash(unittest.TestCase):
    def test_upper_case_names_come_before_lower_case_names_on_every_system(self):
        files = {"a.txt": b"1", "B.txt": b"2", "c/x.txt": b"3", "D/y.txt": b"4", "README.md": b"5", "readme_2.txt": b"6"}      # no two names differ only by case: Windows would make them one file
        with tempfile.TemporaryDirectory() as tmp:
            for rel, data in files.items():
                path = Path(tmp) / rel
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(data)
            self.assertEqual(epc_build.tree_hash(Path(tmp)), expected(files))

    def test_generated_folders_and_caches_do_not_count(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "m.py").write_bytes(b"x")
            before = epc_build.tree_hash(Path(tmp))
            (Path(tmp) / "__pycache__").mkdir()
            (Path(tmp) / "__pycache__" / "m.cpython-315.pyc").write_bytes(b"y")
            self.assertEqual(epc_build.tree_hash(Path(tmp)), before)


if __name__ == "__main__":
    unittest.main()
