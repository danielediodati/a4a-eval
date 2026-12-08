"""Grades one extract_invoice output against the fields its case names in `expected`, and no others."""

import unicodedata
from decimal import Decimal, InvalidOperation


def _text(value):
    return " ".join(unicodedata.normalize("NFC", str(value or "")).split())


def _decimal(value):
    try:
        return Decimal(str(value).strip())
    except (InvalidOperation, AttributeError):
        return None


def _line_matches(got, want):
    """A line of the output that carries what the case expects of one line. The description is a
    part of the line's description, ignoring case; an empty one matches any line."""
    wanted = _text(want.get("description")).casefold()
    if wanted not in _text(got.get("description")).casefold():
        return False
    if "quantity" in want and _decimal(got.get("quantity")) != _decimal(want["quantity"]):
        return False
    if "amount" in want and _decimal(got.get("amount")) != _decimal(want["amount"]):
        return False
    return True


def grade(case, result):
    expected = case.get("expected") or {}
    output = result.get("output") or {}
    if "error" in output:
        return False  # the seam refused: no case expects a refusal
    checks = []
    for key in ("supplier", "invoice_number"):
        if key in expected:  # supplier and number are compared as written, whitespace aside
            checks.append(_text(output.get(key)) == _text(expected[key]))
    for key in ("issue_date", "currency", "status"):
        if key in expected:
            checks.append(output.get(key) == expected[key])
    if "total" in expected:
        checks.append(_decimal(output.get("total")) == _decimal(expected["total"]))
    lines = output.get("lines") or []
    for want in expected.get("lines", []):
        checks.append(any(_line_matches(got, want) for got in lines))
    return bool(checks) and all(checks)
