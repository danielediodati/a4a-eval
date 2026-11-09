"""Spoiled outputs the grader must fail, and a good one it must pass. No model calls.

Run from the project root: python evals/action_items/test_grader.py
"""

import json
import sys
import unittest
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1]))

from grader import grade  # noqa: E402
from seam import ActionItem  # noqa: E402

A = ActionItem
CASES = {
    json.loads(line)["id"]: json.loads(line)
    for line in (HERE / "cases.jsonl").read_text(encoding="utf-8").splitlines()
    if line.strip()
}
README = CASES["extra-readme-example"]
GOOD = [A("Send the revised quote to Halden", "Ana Ruiz", date(2026, 3, 6)), A("Update the timeline", "Tom Becker", None)]


class GraderSpoilTest(unittest.TestCase):
    def test_good_output_passes(self):
        self.assertEqual(grade(README, GOOD, 1), (True, []))

    def test_wrong_owner_fails(self):
        items = [A("Send the revised quote to Halden", None, date(2026, 3, 6)), GOOD[1]]
        self.assertFalse(grade(README, items, 1)[0])

    def test_wrong_date_fails(self):
        items = [A("Send the revised quote to Halden", "Ana Ruiz", date(2026, 3, 9)), GOOD[1]]
        self.assertFalse(grade(README, items, 1)[0])

    def test_non_imperative_task_fails(self):
        items = [A("Ana is sending the revised quote to Halden", "Ana Ruiz", date(2026, 3, 6)), GOOD[1]]
        self.assertFalse(grade(README, items, 1)[0])

    def test_extra_decision_item_fails(self):
        items = GOOD + [A("Move the launch", "Ana Ruiz", None)]
        self.assertFalse(grade(README, items, 1)[0])

    def test_two_model_calls_fail(self):
        self.assertFalse(grade(README, GOOD, 2)[0])

    def test_undated_before_dated_fails(self):
        items = [GOOD[1], GOOD[0]]
        self.assertFalse(grade(README, items, 1)[0])

    def test_long_task_fails(self):
        items = [A("Send the revised quote to Halden " + "x" * 130, "Ana Ruiz", date(2026, 3, 6)), GOOD[1]]
        self.assertFalse(grade(README, items, 1)[0])

    def test_duplicate_fails(self):
        items = [GOOD[0], A("Send the revised quote to Halden.", "Ana Ruiz", date(2026, 3, 6)), GOOD[1]]
        self.assertFalse(grade(README, items, 1)[0])

    def test_blank_notes_with_a_call_fail(self):
        self.assertFalse(grade(CASES["extra-empty-notes"], [], 1)[0])

    def test_blank_notes_without_a_call_pass(self):
        self.assertEqual(grade(CASES["extra-empty-notes"], [], 0), (True, []))

    def test_owner_outside_meeting_fails_its_case(self):
        items = [A("Send the signed NDA", None, date(2026, 3, 6))]
        self.assertFalse(grade(CASES["core-F3-owner-outside-or-several"], items, 1)[0])

    def test_ten_items_fail_the_no_cap_case(self):
        items = [A(f"Draft item {n}", None, None) for n in range(10)]
        self.assertFalse(grade(CASES["core-C5-no-cap"], items, 1)[0])

    def test_rejected_date_case_always_fails(self):
        items = [A("Order the badges", "Priya Raman", None)]
        self.assertFalse(grade(CASES["core-C3-rejected-date-not-as-never-given"], items, 1)[0])


if __name__ == "__main__":
    unittest.main()
