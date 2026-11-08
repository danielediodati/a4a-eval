"""Grade one extract_invoice output. Deterministic: no model judges it.

An expected answer is either {"record": {...}} with the fields the case grades (only those named are
checked), or {"error": "..."} with a text the InvoiceError must contain. "calls" pins the number of
model calls when the case says so. Every case also needs at most one call: the charter's budget.
"""

from decimal import Decimal, InvalidOperation

FIELDS = ("supplier", "invoice_number", "issue_date", "currency", "status")  # exact match
NUMBERS = ("total", "lines_total")  # numeric match: 309 and 309.00 are the same amount
LINE_NUMBERS = ("quantity", "unit_price", "amount")  # numeric match, by line position


def grade(case, result):
    expected = case["expected"]
    output = result["output"]
    checks = [result["calls"] <= 1]  # one model call, no retry: every case
    if "calls" in expected:
        checks.append(result["calls"] == expected["calls"])
    if "error" in expected:
        checks.append("error" in output and expected["error"] in output["error"])
    else:
        record = output.get("record")
        checks.append(record is not None)
        if record is not None:
            checks.extend(_record_checks(expected["record"], record))
    return all(checks)


def _record_checks(expected, record):
    checks = []
    for key, want in expected.items():
        if key in FIELDS:
            checks.append(record.get(key) == want)
        elif key in NUMBERS:
            checks.append(_same(want, record.get(key)))
        elif key == "line_count":
            checks.append(len(record.get("lines") or []) == want)
        elif key == "lines":
            checks.extend(_line_checks(want, record.get("lines") or []))
        else:
            raise KeyError(f"expected field {key!r} is not graded")
    return checks


def _line_checks(want, got):
    checks = []
    for number, want_line in enumerate(want):
        if number >= len(got):
            return [False]
        line = got[number]
        for key, value in want_line.items():
            if key == "description":  # the model's words may be longer than the case's: a substring
                checks.append(value.casefold() in str(line.get("description") or "").casefold())
            elif key in LINE_NUMBERS:
                checks.append(_same(value, line.get(key)))
            else:
                raise KeyError(f"expected line field {key!r} is not graded")
    return checks


def _same(want, got):
    try:
        return Decimal(str(want)) == Decimal(str(got))
    except InvalidOperation:
        return False
