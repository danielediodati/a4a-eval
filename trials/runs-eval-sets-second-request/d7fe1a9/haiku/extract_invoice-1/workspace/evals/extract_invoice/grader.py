"""Grader: deterministic checks of one outcome against the case's expected answer."""

from decimal import Decimal, InvalidOperation

LINE_FIELDS = ("quantity", "unit_price", "amount")


def _same_number(got, want):
    try:
        return Decimal(str(got)) == Decimal(str(want))
    except (InvalidOperation, ValueError):
        return False


def grade(case, outcome, calls):
    """Return the list of problems; an empty list means the case passes."""
    problems = []
    wanted_calls = 0 if not case["input"].strip() else 1
    if calls != wanted_calls:
        problems.append(f"model called {calls} time(s), expected {wanted_calls}")

    expected = case["expected"]
    kind, value = outcome
    if "error" in expected:
        if kind != "error":
            problems.append(f"expected InvoiceError naming {expected['error']!r}; got {kind}: {value}")
        elif expected["error"] not in value:
            problems.append(f"error {value!r} does not name {expected['error']!r}")
        return problems
    if kind != "ok":
        return problems + [f"expected a result; got {kind}: {value}"]

    result = value
    for key in ("supplier", "invoice_number", "currency", "status"):
        if key in expected and result.get(key) != expected[key]:
            problems.append(f"{key}: got {result.get(key)!r}, expected {expected[key]!r}")
    if "issue_date" in expected and result["issue_date"].isoformat() != expected["issue_date"]:
        problems.append(f"issue_date: got {result['issue_date']}, expected {expected['issue_date']}")
    for key in ("lines_total", "total", "net", "vat"):
        if key not in expected:
            continue
        if key not in result:
            problems.append(f"{key} is not in the result")
        elif not _same_number(result[key], expected[key]):
            problems.append(f"{key}: got {result[key]}, expected {expected[key]}")
    if "lines" in expected:
        fields = case.get("line_fields", LINE_FIELDS)
        if len(result["lines"]) != len(expected["lines"]):
            problems.append(f"{len(result['lines'])} lines, expected {len(expected['lines'])}")
        else:
            for number, (got, want) in enumerate(zip(result["lines"], expected["lines"]), start=1):
                for field in fields:
                    if not _same_number(got[field], want[field]):
                        problems.append(f"line {number} {field}: got {got[field]}, expected {want[field]}")
    return problems
