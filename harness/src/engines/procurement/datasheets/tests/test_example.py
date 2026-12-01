"""OPT-16: the small versioned example (`examples/small_board.json`) is the test, the documentation and the call example of the engine: two requirements and an empty catalogue (no candidate is invented)."""
import json
import unittest
from pathlib import Path

from epc_datasheets import build_datasheets

EXAMPLE = Path(__file__).resolve().parents[1] / "examples" / "small_board.json"


def call():
    given = json.loads(EXAMPLE.read_text(encoding="utf-8"))
    return build_datasheets(given["board_name"], given["requirements"], given["catalog"])


class Example(unittest.TestCase):
    def test_the_call_gives_the_same_answer_twice(self):
        self.assertEqual(json.dumps(call(), sort_keys=True), json.dumps(call(), sort_keys=True))

    def test_without_a_catalogue_every_item_is_listed_without_candidate_and_pending_review(self):
        got = call()
        self.assertEqual(got["totals"], {"items": 2, "items_without_candidate": 2})
        self.assertTrue(all(s["review_status"] == "pending review" for s in got["datasheets"]))


if __name__ == "__main__":
    unittest.main()
