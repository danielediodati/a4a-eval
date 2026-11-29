"""Grader for extract_invoice: deterministic. It checks only the fields the case's `expected` names;
the rest of the record is left alone."""

from decimal import Decimal, InvalidOperation


def _dec(value):
    try:
        return Decimal(str(value))
    except (InvalidOperation, ValueError):
        return None


def grade(case, result):
    out = result.get("output")
    if not isinstance(out, dict) or "error" in out:
        return False  # the seam refused the invoice: no record to check
    for key, want in case["expected"].items():
        if key == "descriptions":  # each wanted text appears in some line's description
            found = [str(line.get("description", "")).casefold() for line in out["lines"]]
            if not all(any(text.casefold() in d for d in found) for text in want):
                return False
        elif key == "line_amounts":  # the amounts of the lines, as a multiset
            got = sorted(_dec(line["amount"]) for line in out["lines"])
            if got != sorted(_dec(amount) for amount in want):
                return False
        elif key in ("total", "lines_total"):
            if _dec(out.get(key)) != _dec(want):
                return False
        elif out.get(key) != want:  # supplier, invoice_number, issue_date, currency, status
            return False
    return True
