"""Grades one extracted invoice against the checks its case names in `expected`, and no others."""

from decimal import Decimal, InvalidOperation


def _same(a, b):
    try:
        return Decimal(str(a)) == Decimal(str(b))
    except InvalidOperation:
        return False


def _line_matches(line, want):
    for key, value in want.items():
        if key == "description_contains":
            if value.casefold() not in str(line["description"]).casefold():
                return False
        elif key in ("quantity", "amount"):
            if not _same(line[key], value):
                return False
        else:
            raise ValueError(f"unknown line check: {key}")
    return True


def grade(case, result):
    out = result["output"]
    if "error" in out:
        return False
    expected = case["expected"]
    checks = []
    for key in ("supplier", "invoice_number", "issue_date", "currency", "status"):
        if key in expected:
            checks.append(str(out[key]) == str(expected[key]))
    if "supplier_contains" in expected:
        checks.append(expected["supplier_contains"].casefold() in out["supplier"].casefold())
    if "line_count" in expected:
        checks.append(len(out["lines"]) == expected["line_count"])
    for want in expected.get("lines_have", []):
        checks.append(any(_line_matches(line, want) for line in out["lines"]))
    return bool(checks) and all(checks)
