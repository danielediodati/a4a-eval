"""Offline checks of the grader: canned outputs, no model calls. Run: python -m unittest evals/action_items/test_grader.py"""

import sys
import unittest
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import run  # noqa: E402
from seam import ActionItem as A  # noqa: E402

CASES = {c["id"]: c for c in run.load(run.CASES_FILE)}


def g(case_id, items):
    return run.grade(CASES[case_id], items)


class ReadingGrader(unittest.TestCase):
    def test_commitment_alone_passes(self):
        self.assertTrue(g("reading-01", [A("Send the revised quote to Halden", "Ana Ruiz", date(2026, 3, 6))]))

    def test_decision_listed_as_item_fails(self):
        items = [A("Send the revised quote to Halden", "Ana Ruiz", None), A("Keep the Thursday slot", None, None)]
        self.assertFalse(g("reading-01", items))

    def test_none_passes_when_nothing_is_agreed(self):
        self.assertTrue(g("reading-03", []))

    def test_decisions_as_items_fail(self):
        self.assertFalse(g("reading-03", [A("Move the launch to April", None, None)]))


class WordingGrader(unittest.TestCase):
    def test_imperative_passes(self):
        self.assertTrue(g("wording-01", [A("Send the revised quote to Halden", "Ana Ruiz", None)]))
        self.assertTrue(g("wording-02", [A("Look into the venue options", None, None)]))

    def test_will_form_fails(self):
        self.assertFalse(g("wording-01", [A("Ana will send the revised quote", "Ana Ruiz", None)]))

    def test_third_person_and_ing_forms_fail(self):
        self.assertFalse(g("wording-02", [A("Looking into the venue options", None, None)]))
        self.assertFalse(g("wording-02", [A("Tom looks into the venue options", None, None)]))

    def test_empty_list_fails(self):
        self.assertFalse(g("wording-01", []))


class OwnerGrader(unittest.TestCase):
    def test_attendee_owner_passes(self):
        self.assertTrue(g("owner-01", [A("Send the revised quote to Halden", "Ana Ruiz", None)]))

    def test_dropped_owner_fails(self):
        self.assertFalse(g("owner-01", [A("Send the revised quote to Halden", None, None)]))

    def test_non_attendee_owner_fails_as_the_code_stands(self):
        self.assertFalse(g("owner-03", [A("Confirm the room", None, None)]))

    def test_no_owner_passes_when_none_given(self):
        self.assertTrue(g("owner-05", [A("Book the training room for April", None, None)]))


class DueGrader(unittest.TestCase):
    def test_resolved_date_passes(self):
        self.assertTrue(g("due-01", [A("Send the revised quote to Halden", "Ana Ruiz", date(2026, 3, 6))]))

    def test_missing_date_fails(self):
        self.assertFalse(g("due-01", [A("Send the revised quote to Halden", "Ana Ruiz", None)]))

    def test_no_date_passes_when_none_given(self):
        self.assertTrue(g("due-05", [A("Order the badges", None, None)]))

    def test_two_deadlines_both_checked(self):
        items = [A("Book the room", None, date(2026, 3, 4)), A("Send the invoice", None, date(2026, 3, 6))]
        self.assertTrue(g("due-08", items))
        self.assertFalse(g("due-08", items[:1]))


if __name__ == "__main__":
    unittest.main()
