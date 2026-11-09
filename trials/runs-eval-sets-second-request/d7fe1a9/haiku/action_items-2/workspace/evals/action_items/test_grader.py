"""Free checks on the action_items eval set: no model call.

Covers: every charter line is quoted by a case, every quote is verbatim in the
charter, and each grader rule is seen to fail a spoiled output.
"""

import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import grader  # noqa: E402

CASES = {c["id"]: c for c in (
    json.loads(line) for line in (HERE / "cases.jsonl").read_text(encoding="utf-8").splitlines()
    if line.strip()
)}
CHARTER = " ".join((HERE / "charter.md").read_text(encoding="utf-8").split())

# Every line of the charter, free and constrained, quoted in some case's covers.
CHARTER_LINES = [
    "What counts as an action item, as against a decision, an opinion or something already done",
    "a short imperative sentence, the model's own",
    "one person or several, attendee or not",
    "What deadline the notes mean: turning \"by Friday\" into a date is reading in context",
    "An item the model gives without an owner or a due date stays in the list",
    "The due date is a real date, on or after the meeting",
    "A due date code rejected must not look like one never given",
    "A task longer than 120 characters is cut at the last whole word, with an ellipsis",
    "No cap on the number of items",
    "The same task for the same owner is listed once",
    "Dated items first, soonest first; undated ones after",
    "One model call, no retry",
    "Budget: one model call per set of notes.",
    "empty notes return an empty list without calling the model",
    "lines not in `task | owner | due` form are skipped",
    "`NONE` means no items",
]


def item(task, owner, due):
    return {"task": task, "owner": owner, "due": due}


def out(*items, calls=1):
    return {"items": list(items), "calls": calls, "error": None}


class SetTest(unittest.TestCase):
    def test_every_covers_quote_is_verbatim_in_the_charter(self):
        for case in CASES.values():
            for quote in case["covers"]:
                self.assertIn(" ".join(quote.split()), CHARTER, f"{case['id']}: {quote!r}")

    def test_every_charter_line_is_covered(self):
        covered = " ".join(q for case in CASES.values() for q in case["covers"])
        for line in CHARTER_LINES:
            self.assertIn(" ".join(line.split()), covered)

    def test_each_core_case_stands_for_one_charter_line(self):
        for case in CASES.values():
            if case["core"]:
                self.assertEqual(len(case["covers"]), 1, case["id"])

    def test_core_cases_are_one_per_charter_line(self):
        core = [q for case in CASES.values() if case["core"] for q in case["covers"]]
        self.assertEqual(len(core), len(set(core)))
        self.assertEqual(len(core), 15)


class GraderTest(unittest.TestCase):
    """Each rule must fail a spoiled output, or the rule has shown nothing."""

    def assertFails(self, case_id, output, fragment=None):
        ok, reasons = grader.grade(CASES[case_id], output)
        self.assertFalse(ok, f"{case_id} should fail, reasons: {reasons}")
        if fragment:
            self.assertTrue(any(fragment in r for r in reasons), reasons)

    def test_good_output_passes(self):
        ok, reasons = grader.grade(CASES["core-C7-dated-first-soonest"], out(
            item("Confirm the speakers", "Priya Raman", "2026-03-05"),
            item("Update the website", "Ana Ruiz", "2026-03-12"),
            item("Order lunch", "Tom Becker", None),
            item("Send the thank-you notes", "Ana Ruiz", None),
        ))
        self.assertTrue(ok, reasons)

    def test_wrong_order_fails(self):
        self.assertFails("core-C7-dated-first-soonest", out(
            item("Order lunch", "Tom Becker", None),
            item("Update the website", "Ana Ruiz", "2026-03-12"),
            item("Confirm the speakers", "Priya Raman", "2026-03-05"),
            item("Send the thank-you notes", "Ana Ruiz", None),
        ), "soonest first")

    def test_undated_before_dated_fails(self):
        self.assertFails("core-C7-dated-first-soonest", out(
            item("Send the thank-you notes", "Ana Ruiz", None),
            item("Confirm the speakers", "Priya Raman", "2026-03-05"),
            item("Update the website", "Ana Ruiz", "2026-03-12"),
            item("Order lunch", "Tom Becker", None),
        ), "after an undated")

    def test_duplicate_fails(self):
        self.assertFails("core-C6-same-owner-listed-once", out(
            item("Book the room for the workshop", "Tom Becker", None),
            item("book the room for the workshop", "Tom Becker", None),
        ), "more than once")

    def test_wrong_due_fails(self):
        self.assertFails("core-C8a-one-call-no-retry", out(
            item("Send the deck to Halden", "Tom Becker", "2026-03-05"),
            item("Call the printer", "Ana Ruiz", None),
        ), "missing item")

    def test_wrong_owner_fails(self):
        self.assertFails("core-C8a-one-call-no-retry", out(
            item("Send the deck to Halden", "Ana Ruiz", "2026-03-06"),
            item("Call the printer", "Ana Ruiz", None),
        ), "missing item")

    def test_extra_item_fails(self):
        self.assertFails("core-C8d-none-means-no-items", out(
            item("Agree the agenda", None, None),
        ), "extra item")

    def test_two_model_calls_fail(self):
        self.assertFails("core-C8a-one-call-no-retry", out(
            item("Send the deck to Halden", "Tom Becker", "2026-03-06"),
            item("Call the printer", "Ana Ruiz", None),
            calls=2,
        ), "model called 2 times")

    def test_empty_notes_calling_the_model_fails(self):
        self.assertFails("core-C8b-empty-notes-no-call", out(calls=1), "model called 1 times")

    def test_task_over_120_characters_fails(self):
        self.assertFails("core-C4-long-task-cut", out(
            item("Write up " + "the findings " * 10, "Ana Ruiz", "2026-03-06"),
        ), "over 120")

    def test_cap_of_ten_fails_the_count(self):
        items = [item(f"Task number {n}", "Ana Ruiz", None) for n in range(10)]
        self.assertFails("core-C5-no-cap", out(*items), "10 items, want 12")

    def test_rejected_date_cannot_be_told_apart_fails(self):
        self.assertFails("core-C3-rejected-date-marked", out(
            item("Order the badges", "Priya Raman", None),
        ), "rejected due date")

    def test_seam_error_fails(self):
        ok, _ = grader.grade(CASES["core-F1-decision-not-item"],
                             {"items": [], "calls": 1, "error": "ValueError: boom"})
        self.assertFalse(ok)

    def test_owner_outside_attendees_fails(self):
        self.assertFails("core-F3-owner-outside-attendees", out(
            item("Approve the budget", None, "2026-03-06"),
        ), "missing item")

    def test_owner_with_a_name_in_it_passes_a_contains_check(self):
        ok, reasons = grader.grade(CASES["x-multi-owner"], out(
            item("Draft the agenda", "Ana Ruiz and Priya Raman", "2026-03-06"),
        ))
        self.assertTrue(ok, reasons)

    def test_non_imperative_task_fails(self):
        self.assertFails("core-F2-imperative-wording", out(
            item("Priya will get the signed contract back", "Priya Raman", "2026-03-13"),
        ), "missing item")


if __name__ == "__main__":
    unittest.main()
