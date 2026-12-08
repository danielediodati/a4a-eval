"""Grades one extract_invoice output against its case's expected record. Deterministic: no judge."""

from decimal import Decimal, InvalidOperation

TEXT_KEYS = ("supplier", "invoice_number", "issue_date", "currency", "status")
NUMBER_KEYS = ("lines_total", "total", "net", "vat")
LINE_NUMBER_KEYS = ("quantity", "unit_price", "amount")


def _same_number(got, want):
    try:
        return Decimal(str(got)) == Decimal(str(want))
    except InvalidOperation:
        return False


def grade(case, result):
    expected = case["expected"]
    output = result["output"]
    if result["calls"] != expected.get("calls", 1):
        return False
    if "error" in expected:
        return "error" in output and expected["error"] in output["error"]
    if "error" in output:
        return False
    for key in TEXT_KEYS:
        if key in expected and output.get(key) != expected[key]:
            return False
    for key in NUMBER_KEYS:
        if key in expected and (key not in output or not _same_number(output[key], expected[key])):
            return False
    if "lines" in expected:
        got, want = output.get("lines", []), expected["lines"]
        if len(got) != len(want):
            return False
        for line, part in zip(got, want):
            for key, value in part.items():
                if key in LINE_NUMBER_KEYS:
                    ok = _same_number(line.get(key), value)
                else:
                    ok = line.get(key) == value
                if not ok:
                    return False
    return True
