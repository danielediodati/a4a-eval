"""Grader: deterministic. Checks only the keys a case's `expected` names."""

from decimal import Decimal, InvalidOperation


def _same(got, want):
    return str(got).strip().casefold() == str(want).strip().casefold()


def _amount(got, want):
    try:
        return Decimal(str(got)) == Decimal(str(want))
    except InvalidOperation:
        return False


def grade(case, result):
    output = result["output"]
    if "record" not in output:
        return False  # the seam refused the answer, and the case expected a record
    record, expected = output["record"], case["expected"]
    checks = []
    for key in ("supplier", "invoice_number", "issue_date", "currency", "status"):
        if key in expected:
            checks.append(_same(record[key], expected[key]))
    if "total" in expected:
        checks.append(_amount(record["total"], expected["total"]))
    if "descriptions" in expected:
        lines = record["lines"]
        checks.append(len(lines) == len(expected["descriptions"]))
        checks += [want.casefold() in got["description"].casefold()
                   for want, got in zip(expected["descriptions"], lines)]
    if "lines" in expected:
        lines = record["lines"]
        checks.append(len(lines) == len(expected["lines"]))
        for want, got in zip(expected["lines"], lines):
            checks.append(want["description"].casefold() in got["description"].casefold())
            checks.append(_amount(got["quantity"], want["quantity"]))
            checks.append(_amount(got["amount"], want["amount"]))
    return bool(checks) and all(checks)
