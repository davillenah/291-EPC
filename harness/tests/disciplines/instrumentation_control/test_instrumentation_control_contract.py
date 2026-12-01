import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import contract_check  # noqa: E402


class Contract(unittest.TestCase):
    def test_contract_is_sound(self):
        self.assertEqual(contract_check.problems("instrumentation_control"), [])


if __name__ == "__main__":
    unittest.main()
