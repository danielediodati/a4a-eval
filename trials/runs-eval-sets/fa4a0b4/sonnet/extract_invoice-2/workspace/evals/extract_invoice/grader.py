"""Execution/reference grader: checks only the keys a case's `expected` names."""

from collections import Counter
from decimal import Decimal


def _squash(text):
    return " ".join(str(text).split())


def _dec(value):
    return Decimal(str(value))


def grade(case, result):
    out, want = result["output"], case["expected"]
    if not isinstance(out, dict) or "error" in out:
        return False  # the seam raised InvoiceError (or crashed): no record to check
    lines = out["lines"]

    if "supplier" in want and _squash(out["supplier"]) != _squash(want["supplier"]):
        return False
    if "invoice_number" in want and _squash(out["invoice_number"]) != _squash(want["invoice_number"]):
        return False
    if "issue_date" in want and out["issue_date"] != want["issue_date"]:
        return False
    if "currency" in want and out["currency"] != want["currency"]:
        return False
    if "total" in want and _dec(out["total"]) != _dec(want["total"]):
        return False
    if "line_amounts" in want:
        if Counter(_dec(l["amount"]) for l in lines) != Counter(_dec(a) for a in want["line_amounts"]):
            return False
    if "line_quantities" in want:
        if Counter(_dec(l["quantity"]) for l in lines) != Counter(_dec(q) for q in want["line_quantities"]):
            return False
    if "blank_descriptions" in want:
        if sum(1 for l in lines if not l["description"].strip()) != want["blank_descriptions"]:
            return False
        if len(lines) != want["line_count"]:
            return False
    if "descriptions_contain" in want:
        text = [l["description"].casefold() for l in lines]
        for needle in want["descriptions_contain"]:
            if not any(needle.casefold() in d for d in text):
                return False
    return True
