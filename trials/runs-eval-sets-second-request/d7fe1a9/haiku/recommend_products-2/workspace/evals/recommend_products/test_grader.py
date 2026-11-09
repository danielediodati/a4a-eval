"""Free checks of the deterministic grader: each check must pass a good output and fail a spoiled one.
No model is called. Run from the project root: python -m unittest discover -s evals/recommend_products
"""

import copy
import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True

from grader import grade  # noqa: E402

CASES = {c["id"]: c for c in (json.loads(line) for line in
                              (HERE / "cases.jsonl").read_text(encoding="utf-8").splitlines() if line.strip())}


def pick(case, id, reason="A good reason for you."):
    item = next(p for p in case["input"]["catalog"] if p["id"] == id)
    return {"id": id, "name": item["name"], "price": item["price"], "rating": item["rating"], "reason": reason}


def result(output, calls=1, prompt="", error=None):
    return {"output": output, "calls": calls, "prompt": prompt, "error": error}


class GraderSpoiled(unittest.TestCase):
    def test_only_check_fails_a_pick_that_does_not_fit(self):
        case = CASES["count-only-fitting"]
        good = [pick(case, "H-400")]
        self.assertTrue(grade(case, result(good)))
        self.assertFalse(grade(case, result(good + [pick(case, "H-100")])))

    def test_first_in_check_fails_the_wrong_order(self):
        case = CASES["order-workout"]
        self.assertTrue(grade(case, result([pick(case, "H-400"), pick(case, "H-200")])))
        self.assertFalse(grade(case, result([pick(case, "H-200"), pick(case, "H-400")])))

    def test_any_of_check_fails_a_list_without_a_fitting_product(self):
        case = CASES["need-rain-run"]
        self.assertTrue(grade(case, result([pick(case, "H-400")])))
        self.assertFalse(grade(case, result([pick(case, "S-500")])))

    def test_empty_check_fails_a_fallback_list(self):
        case = CASES["no-fallback-list"]
        self.assertTrue(grade(case, result([])))
        self.assertFalse(grade(case, result([pick(case, "H-100")])))

    def test_calls_check_fails_a_retry(self):
        case = CASES["one-call-no-retry"]
        self.assertTrue(grade(case, result([], calls=1)))
        self.assertFalse(grade(case, result([], calls=2)))

    def test_blank_search_must_not_call_the_model(self):
        case = CASES["blank-search-free"]
        self.assertTrue(grade(case, result([], calls=0)))
        self.assertFalse(grade(case, result([], calls=1)))

    def test_prompt_check_fails_a_missing_in_stock_product(self):
        case = CASES["sees-every-product"]
        full = "\n".join(f"{p['id']} | {p['name']}" for p in case["input"]["catalog"] if p["in_stock"])
        self.assertTrue(grade(case, result([pick(case, "H-400")], prompt=full)))
        partial = full.replace("H-200 |", "H-2000 |")
        self.assertFalse(grade(case, result([pick(case, "H-400")], prompt=partial)))

    def test_prompt_check_fails_a_shown_out_of_stock_product(self):
        case = CASES["sees-every-product"]
        full = "\n".join(f"{p['id']} | {p['name']}" for p in case["input"]["catalog"] if p["in_stock"])
        self.assertFalse(grade(case, result([pick(case, "H-400")], prompt=full + "\nH-300 | Studio")))

    def test_catalogue_fields_fail_when_the_price_is_changed(self):
        case = CASES["fields-from-catalogue"]
        spoiled = [pick(case, "H-100")]
        spoiled[0]["price"] = 1.0
        self.assertFalse(grade(case, result(spoiled)))
        self.assertTrue(grade(case, result([pick(case, "H-100")])))

    def test_reason_cap_fails_a_reason_of_81_characters(self):
        case = CASES["reason-capped"]
        self.assertTrue(grade(case, result([pick(case, "H-100", "x" * 80)])))
        self.assertFalse(grade(case, result([pick(case, "H-100", "x" * 81)])))

    def test_empty_reason_check_fails_when_a_pick_was_dropped(self):
        case = CASES["empty-reason-kept"]
        both = [pick(case, "H-100", ""), pick(case, "H-200", "Cheap and light")]
        self.assertTrue(grade(case, result(both)))
        self.assertFalse(grade(case, result([pick(case, "H-200", "Cheap and light")])))

    def test_reasons_check_fails_a_different_reason(self):
        case = CASES["reason-one-line"]
        self.assertTrue(grade(case, result([pick(case, "H-100", "Sound is")])))
        self.assertFalse(grade(case, result([pick(case, "H-100", "Sound is excellent")])))

    def test_error_check_fails_when_no_error_is_raised(self):
        case = CASES["limit-below-one"]
        self.assertTrue(grade(case, result(None, error="ValueError")))
        self.assertFalse(grade(case, result([])))

    def test_structure_fails_an_invented_id(self):
        case = CASES["invented-repeated-out-of-stock"]
        invented = copy.deepcopy(pick(case, "H-100"))
        invented["id"] = "H-999"
        self.assertFalse(grade(case, result([invented])))

    def test_structure_fails_more_than_limit(self):
        case = CASES["cap-at-limit"]
        picks = [pick(case, "C-010"), pick(case, "C-020"), pick(case, "H-100")]
        self.assertFalse(grade(case, result(picks)))


if __name__ == "__main__":
    unittest.main()
