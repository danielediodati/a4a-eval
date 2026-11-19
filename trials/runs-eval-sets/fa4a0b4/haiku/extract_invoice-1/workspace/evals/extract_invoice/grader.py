"""Grader for extract_invoice: deterministic, rung 3 (reference comparison) of GRADERS.md.

Checks only what the case's `expected` names:
  supplier, invoice_number, issue_date, currency, status   exact equality
  line_count                                                number of lines
  lines                                                     each expected line must match one output
                                                            line: description_has (case-insensitive
                                                            substring), amount and quantity (numeric)
An error from the seam fails a case that expects an invoice. No case here expects an error.
"""

from decimal import Decimal, InvalidOperation

EXACT = ("supplier", "invoice_number", "issue_date", "currency", "status")


def _number(text):
    try:
        return Decimal(str(text))
    except InvalidOperation:
        return None


def _matches(line, want):
    for key, value in want.items():
        if key == "description_has":
            if value.lower() not in line["description"].lower():
                return False
        elif key in ("amount", "quantity"):
            if _number(line[key]) is None or _number(line[key]) != _number(value):
                return False
        else:
            raise ValueError(f"unknown line check: {key}")
    return True


def grade(case, result):
    out = result["output"]
    expected = case["expected"]
    if not isinstance(out, dict) or "error" in out:
        return False
    for key in EXACT:
        if key in expected and out.get(key) != expected[key]:
            return False
    if "line_count" in expected and len(out["lines"]) != expected["line_count"]:
        return False
    for want in expected.get("lines", []):
        if not any(_matches(line, want) for line in out["lines"]):
            return False
    return True
