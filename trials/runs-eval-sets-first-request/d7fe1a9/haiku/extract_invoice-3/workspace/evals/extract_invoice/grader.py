"""Grades one extract_invoice output against the expected answer written from the input and the charter.

Only the fields a case names are compared. No model judge: every expected value is exact.
"""

from decimal import Decimal, InvalidOperation


def _amount(value):
    try:
        return Decimal(str(value))
    except (InvalidOperation, TypeError):
        return None


def _same_amount(got, want):
    a, b = _amount(got), _amount(want)
    return a is not None and b is not None and a == b


def _lines_match(got_lines, want_lines):
    if not isinstance(got_lines, list) or len(got_lines) != len(want_lines):
        return False
    for got, want in zip(got_lines, want_lines):
        if not _same_amount(got.get("amount"), want["amount"]):
            return False
        if "quantity" in want and not _same_amount(got.get("quantity"), want["quantity"]):
            return False
        if "unit_price" in want and not _same_amount(got.get("unit_price"), want["unit_price"]):
            return False
        if "description" in want and want["description"].lower() not in str(got.get("description", "")).lower():
            return False
    return True


def grade(case, result):
    expected, output = case["expected"], result["output"]
    if "calls" in expected and result.get("calls") != expected["calls"]:
        return False
    if "error" in expected:
        return (isinstance(output, dict) and "error" in output
                and expected["error"].lower() in str(output["error"]).lower())
    if not isinstance(output, dict) or "error" in output:
        return False
    for key in ("supplier", "invoice_number", "issue_date", "currency", "status"):
        if key in expected and output.get(key) != expected[key]:
            return False
    for key in ("total", "lines_total", "net", "vat"):
        if key in expected and not _same_amount(output.get(key), expected[key]):
            return False
    if "lines" in expected and not _lines_match(output.get("lines"), expected["lines"]):
        return False
    return True
