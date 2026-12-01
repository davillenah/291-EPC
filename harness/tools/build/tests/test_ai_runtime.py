import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import json  # noqa: E402

import ai_runtime as ar  # noqa: E402

SCHEMA = json.loads(ar.SCHEMA.read_text(encoding="utf-8"))


class AiRuntime(unittest.TestCase):
    def test_file_is_valid(self):
        self.assertEqual(ar.problems(ar.load(), SCHEMA), [])

    def test_model_or_effort_is_rejected_at_any_depth(self):
        cfg = ar.load()
        cfg["research"]["model"] = "haiku"
        cfg["effort"] = "low"
        self.assertEqual(len([p for p in ar.problems(cfg, SCHEMA) if "roster" in p]), 2)

    def test_multi_agent_is_data(self):
        cfg = ar.load()
        cfg["multi_agent"] = True
        self.assertEqual(ar.problems(cfg, SCHEMA), [])


if __name__ == "__main__":
    unittest.main()
