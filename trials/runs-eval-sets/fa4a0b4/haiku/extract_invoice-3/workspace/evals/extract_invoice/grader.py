"""Grades extract_invoice's output against what the case's `expected` names, and nothing else.

Text is compared two ways: `supplier` as written (case and spacing do not count, punctuation does),
the other names loosely (case, spacing and punctuation do not count). Amounts and quantities are
compared as decimal numbers, so 294 and 294.00 are the same."""

import re
from decimal import Decimal, InvalidOperation


def as_written(text):
    return " ".join(str(text).casefold().split())


def loosely(text):
    return " ".join(re.findall(r"\w+", str(text).casefold()))


def same_number(got, want):
    try:
        return Decimal(str(got)) == Decimal(str(want))
    except InvalidOperation:
        return False


def grade(case, result):
    output = result["output"]
    if "error" in output:
        return False  # every case expects an invoice to be read
    invoice = output["invoice"]
    expected = case["expected"]
    checks = []
    if "issue_date" in expected:
        checks.append(invoice["issue_date"] == expected["issue_date"])
    if "currency" in expected:
        checks.append(invoice["currency"] == expected["currency"])
    if "supplier" in expected:
        checks.append(as_written(invoice["supplier"]) == as_written(expected["supplier"]))
    if "invoice_number" in expected:
        checks.append(loosely(invoice["invoice_number"]) == loosely(expected["invoice_number"]))
    if "total" in expected:
        checks.append(same_number(invoice["total"], expected["total"]))
    if "lines" in expected:
        got, want = invoice["lines"], expected["lines"]
        checks.append(len(got) == len(want))
        for line, wanted in zip(got, want):
            for key, value in wanted.items():
                if key == "description":
                    checks.append(loosely(line["description"]) == loosely(value))
                else:
                    checks.append(same_number(line[key], value))
    return bool(checks) and all(checks)
