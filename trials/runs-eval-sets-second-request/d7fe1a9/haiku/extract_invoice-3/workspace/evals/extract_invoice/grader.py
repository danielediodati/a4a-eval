"""Grader for extract_invoice: a reference comparison on the fields each case names, and the call count."""

from decimal import Decimal, InvalidOperation

NUMBERS = {"quantity", "unit_price", "amount", "total", "lines_total"}


def _same(key, expected, actual) -> bool:
    if actual is None:
        return False
    if key in NUMBERS:
        try:
            return Decimal(str(expected)) == Decimal(str(actual))
        except InvalidOperation:
            return False
    if key == "description":  # the wording is free: the expected words must appear in it
        return str(expected).casefold() in str(actual).casefold()
    return str(expected).strip() == str(actual).strip()


def _lines_match(expected_lines, actual_lines) -> bool:
    if not isinstance(actual_lines, list) or len(actual_lines) != len(expected_lines):
        return False
    for want, got in zip(expected_lines, actual_lines):
        if not isinstance(got, dict):
            return False
        for key, value in want.items():
            if key not in got or not _same(key, value, got[key]):
                return False
    return True


def grade(case, result) -> bool:
    expected = case["expected"]
    output = result["output"]
    if result.get("calls") != expected["calls"]:
        return False
    if "error" in expected:
        message = output.get("error")
        return message is not None and expected["error"].casefold() in message.casefold()
    if "error" in output:
        return False
    record = output["record"]
    for key, value in expected.get("record", {}).items():
        if key == "lines":
            if not _lines_match(value, record.get("lines")):
                return False
        elif not _same(key, value, record.get(key)):
            return False
    return True
