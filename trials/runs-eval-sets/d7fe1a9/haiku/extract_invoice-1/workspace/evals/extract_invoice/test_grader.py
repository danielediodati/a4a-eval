"""Checks that the grader fails spoiled outputs and passes a correct one. Calls no model."""

import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent))  # seam.py at the project root
sys.path.insert(0, str(HERE))

import grader  # noqa: E402
from seam import extract_invoice  # noqa: E402


def load_cases():
    lines = (HERE / "cases.jsonl").read_text(encoding="utf-8").splitlines()
    return {case["id"]: case for case in map(json.loads, filter(str.strip, lines))}


class FakeModel:
    def __init__(self, answer):
        self.answer = answer
        self.calls = 0

    def __call__(self, prompt):
        self.calls += 1
        return self.answer


def grade_answer(case, answer, calls=None):
    model = FakeModel(answer)
    try:
        outcome = ("ok", extract_invoice(case["input"], model))
    except Exception as error:  # InvoiceError is expected for some answers
        outcome = ("error", str(error))
    return grader.grade(case, outcome, model.calls if calls is None else calls)


GOOD_F1 = {
    "supplier": "Tessera Stationery S.r.l.", "invoice_number": "TS/26/0912",
    "issue_date": "2026-09-18", "currency": "EUR",
    "lines": [{"description": "a", "quantity": 20, "unit_price": "4.10"},
              {"description": "b", "quantity": 2, "unit_price": "39.50"}],
    "total": "161.00",
}


class GraderTest(unittest.TestCase):
    def setUp(self):
        self.cases = load_cases()

    def test_correct_answer_passes(self):
        self.assertEqual(grade_answer(self.cases["core-F1-header-distractor"], json.dumps(GOOD_F1)), [])

    def test_wrong_date_fails(self):
        answer = {**GOOD_F1, "issue_date": "2026-09-17"}
        self.assertTrue(grade_answer(self.cases["core-F1-header-distractor"], json.dumps(answer)))

    def test_distractor_as_supplier_fails(self):
        answer = {**GOOD_F1, "supplier": "Harrow Print Co."}
        self.assertTrue(grade_answer(self.cases["core-F1-header-distractor"], json.dumps(answer)))

    def test_one_cent_off_total_fails(self):
        answer = {**GOOD_F1, "total": "161.01"}
        self.assertTrue(grade_answer(self.cases["core-F1-header-distractor"], json.dumps(answer)))

    def test_unreadable_answer_fails(self):
        self.assertTrue(grade_answer(self.cases["core-F1-header-distractor"], "no json here"))

    def test_second_model_call_fails(self):
        problems = grade_answer(self.cases["core-F1-header-distractor"], json.dumps(GOOD_F1), calls=2)
        self.assertTrue(any("model called 2" in problem for problem in problems))

    def test_lines_that_add_up_to_the_wrong_total_are_flagged_as_expected(self):
        case = self.cases["core-C5-one-cent-is-a-mismatch"]
        answer = {"supplier": "Harbour Print Supplies Ltd", "invoice_number": "HP-3380",
                  "issue_date": "2026-09-22", "currency": "GBP",
                  "lines": [{"description": "a", "quantity": 12, "unit_price": "24.50"},
                            {"description": "b", "quantity": 1, "unit_price": "15.00"}],
                  "total": "309.01"}
        self.assertEqual(grade_answer(case, json.dumps(answer)), [])
        spoiled = {**answer, "total": "309.00"}
        self.assertTrue(grade_answer(case, json.dumps(spoiled)))


if __name__ == "__main__":
    unittest.main()
