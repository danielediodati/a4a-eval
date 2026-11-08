"""Check that the grader passes right outputs and fails spoiled ones. Makes no model call.

    python evals/extract_invoice/check_grader.py
"""

import copy
import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))

import grader  # noqa: E402

CASES = {case["id"]: case for case in map(json.loads, (HERE / "cases.jsonl").read_text(encoding="utf-8").splitlines())}

RIGHT_RECORD = {
    "supplier": "Bright Harbor Foods LLC",
    "invoice_number": "BH-7731",
    "issue_date": "2026-02-10",
    "currency": "USD",
    "lines": [{"description": "Coffee beans, 5 kg bag", "quantity": "4", "unit_price": "31.5", "amount": "126.00"}],
    "lines_total": "126.00",
    "total": "126.00",
    "status": "ok",
}


def result(output, calls=1):
    return {"output": output, "calls": calls}


class GraderTest(unittest.TestCase):
    def test_right_record_passes(self):
        self.assertTrue(grader.grade(CASES["core-F2-us-date"], result({"record": RIGHT_RECORD})))

    def test_day_month_date_fails(self):
        spoiled = copy.deepcopy(RIGHT_RECORD)
        spoiled["issue_date"] = "2026-10-02"
        self.assertFalse(grader.grade(CASES["core-F2-us-date"], result({"record": spoiled})))

    def test_second_model_call_fails(self):
        self.assertFalse(grader.grade(CASES["core-F2-us-date"], result({"record": RIGHT_RECORD}, calls=2)))

    def test_error_expected_but_record_returned_fails(self):
        self.assertFalse(grader.grade(CASES["core-C6-no-issue-date"], result({"record": RIGHT_RECORD})))

    def test_error_naming_the_field_passes_on_one_call(self):
        self.assertTrue(grader.grade(CASES["core-C6-no-issue-date"], result({"error": "issue_date is missing"})))

    def test_error_after_two_calls_fails(self):
        self.assertFalse(grader.grade(CASES["core-C6-no-issue-date"],
                                      result({"error": "issue_date is missing"}, calls=2)))

    def test_read_amount_instead_of_computed_fails(self):
        out = {"record": {"lines": [{"description": "Cable ties", "quantity": "3", "unit_price": "0.335",
                                     "amount": "1.00"}], "status": "ok", "total": "5.01"}}
        self.assertFalse(grader.grade(CASES["core-C4-computed-amount"], result(out)))

    def test_computed_amount_passes(self):
        out = {"record": {"lines": [{"description": "Cable ties", "quantity": "3", "unit_price": "0.335",
                                     "amount": "1.01"}], "status": "ok", "total": "5.01"}}
        self.assertTrue(grader.grade(CASES["core-C4-computed-amount"], result(out)))

    def test_ok_status_on_a_one_cent_difference_fails(self):
        self.assertFalse(grader.grade(CASES["core-C5-one-cent"], result({"record": {"status": "ok"}})))

    def test_blank_description_passes(self):
        lines = [{"description": "", "quantity": "1", "unit_price": "90", "amount": "90"},
                 {"description": "", "quantity": "2", "unit_price": "15", "amount": "30"}]
        out = {"record": {"status": "ok", "lines": lines, "total": "120.00", "lines_total": "120.00"}}
        self.assertTrue(grader.grade(CASES["core-F7-blank-description"], result(out)))

    def test_missing_line_fails(self):
        lines = [{"description": "x", "quantity": "1", "unit_price": "90", "amount": "90"}]
        out = {"record": {"status": "ok", "lines": lines, "total": "120.00"}}
        self.assertFalse(grader.grade(CASES["core-F7-blank-description"], result(out)))


if __name__ == "__main__":
    unittest.main()
