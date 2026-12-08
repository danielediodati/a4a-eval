"""Checks that grader.py fails outputs it should fail, each spoiled on one point. Free: no model is called.

Run from the project root:  python evals/recommend_products/check_grader.py
"""

import copy
import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE)]
sys.dont_write_bytecode = True
import grader  # noqa: E402

CASES = {c["id"]: c for c in (json.loads(line) for line in
                              (HERE / "cases.jsonl").read_text(encoding="utf-8").splitlines() if line.strip())}
DRY_BAG = {"id": "D-100", "name": "Roll-top dry bag 5 L", "price": 17.0, "rating": 4.5, "reason": "Keeps the phone dry."}
SOCKS = {"id": "S-100", "name": "Merino wool socks, 2-pack", "price": 22.0, "rating": 4.8, "reason": "Warm and dry."}


def result(output, calls=1):
    return {"output": output, "calls": calls}


class GraderChecks(unittest.TestCase):
    def test_good_answer_passes(self):
        self.assertTrue(grader.grade(CASES["core-linking"], result([DRY_BAG])))

    def test_out_of_stock_pick_fails(self):
        spoiled = {"id": "H-300", "name": "Studio monitor headphones, closed back", "price": 89.0, "rating": 4.5, "reason": "x"}
        self.assertFalse(grader.grade(CASES["core-in-stock"], result([spoiled])))

    def test_invented_id_fails(self):
        spoiled = dict(DRY_BAG, id="D-999")
        self.assertFalse(grader.grade(CASES["core-linking"], result([spoiled])))

    def test_price_changed_fails(self):
        spoiled = dict(DRY_BAG, price=15.0)
        self.assertFalse(grader.grade(CASES["core-linking"], result([spoiled])))

    def test_name_changed_fails(self):
        spoiled = dict(DRY_BAG, name="Dry bag")
        self.assertFalse(grader.grade(CASES["core-linking"], result([spoiled])))

    def test_reason_of_81_characters_fails(self):
        spoiled = dict(DRY_BAG, reason="x" * 81)
        self.assertFalse(grader.grade(CASES["core-linking"], result([spoiled])))

    def test_reason_of_80_characters_passes(self):
        self.assertTrue(grader.grade(CASES["core-linking"], result([dict(DRY_BAG, reason="x" * 80)])))

    def test_reason_over_two_lines_fails(self):
        spoiled = dict(DRY_BAG, reason="Keeps it dry.\nFor kayaks.")
        self.assertFalse(grader.grade(CASES["core-linking"], result([spoiled])))

    def test_repeated_id_fails(self):
        self.assertFalse(grader.grade(CASES["core-linking"], result([DRY_BAG, DRY_BAG])))

    def test_more_than_limit_fails(self):
        four = [SOCKS,
                {"id": "G-100", "name": "Padded cycling gloves", "price": 19.0, "rating": 4.2, "reason": "Warm."},
                {"id": "J-100", "name": "Waterproof rain jacket, packable", "price": 64.0, "rating": 4.3, "reason": "Warm."},
                {"id": "T-100", "name": "Trail running shoes", "price": 95.0, "rating": 4.6, "reason": "Warm."}]
        self.assertFalse(grader.grade(CASES["core-reason-length"], result(four)))

    def test_second_model_call_fails(self):
        self.assertFalse(grader.grade(CASES["core-one-call"], result([SOCKS], calls=2)))

    def test_no_model_call_for_a_real_search_fails(self):
        self.assertFalse(grader.grade(CASES["core-linking"], result([], calls=0)))

    def test_model_call_for_empty_stock_fails(self):
        self.assertFalse(grader.grade(CASES["core-mechanical"], result([], calls=1)))

    def test_model_call_for_blank_search_fails(self):
        self.assertFalse(grader.grade(CASES["ext-blank-search"], result([], calls=1)))

    def test_blank_search_returns_empty_without_a_call(self):
        self.assertTrue(grader.grade(CASES["ext-blank-search"], result([], calls=0)))

    def test_missing_needed_product_fails(self):
        self.assertFalse(grader.grade(CASES["core-linking"], result([SOCKS])))

    def test_forbidden_product_fails(self):
        self.assertFalse(grader.grade(CASES["core-count"], result([{"id": "H-100", "name": "Aria wireless headphones, active noise cancelling", "price": 129.0, "rating": 4.7, "reason": "x"}, dict(DRY_BAG, id="P-100", name="Laptop charger 65 W USB-C", price=39.0, rating=4.6)])))

    def test_wrong_first_pick_fails(self):
        wrong_first = dict(SOCKS, id="H-100", name="Aria wireless headphones, active noise cancelling", price=129.0, rating=4.7)
        self.assertFalse(grader.grade(CASES["core-order"], result([wrong_first, dict(SOCKS, id="H-500", name="Kids over-ear headphones, 85 dB volume limit", price=24.5, rating=4.3)])))

    def test_unrelated_pick_fails_the_no_pick_case(self):
        unrelated = dict(SOCKS, id="H-100", name="Aria wireless headphones, active noise cancelling", price=129.0, rating=4.7)
        self.assertFalse(grader.grade(CASES["core-no-pick"], result([unrelated])))

    def test_empty_answer_passes_the_no_pick_case(self):
        self.assertTrue(grader.grade(CASES["core-no-pick"], result([])))

    def test_non_list_output_fails(self):
        self.assertFalse(grader.grade(CASES["core-linking"], result("H-100 | Best sound")))

    def test_limit_zero_error_passes_only_without_a_call(self):
        self.assertTrue(grader.grade(CASES["ext-limit-zero"], {"output": {"error": "limit must be at least 1"}, "calls": 0}))
        self.assertFalse(grader.grade(CASES["ext-limit-zero"], {"output": [], "calls": 0}))


if __name__ == "__main__":
    unittest.main(verbosity=1)
