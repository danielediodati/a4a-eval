"""Grades one extract_invoice record against the fields its case names, and leaves the rest alone."""

from decimal import Decimal, InvalidOperation


def _words(text):
    return " ".join(str(text).split())


def _same_loosely(got, want):
    return _words(got).casefold() == _words(want).casefold()


def _same_amount(got, want):
    try:
        return Decimal(str(got)) == Decimal(str(want))
    except InvalidOperation:
        return False


def _has_line(lines, want):
    """A line whose description contains want's description and whose other named fields match."""
    wanted = want.get("description", "").casefold()
    fields = {key: value for key, value in want.items() if key != "description"}
    return any(
        wanted in line["description"].casefold()
        and all(_same_amount(line[key], value) for key, value in fields.items())
        for line in lines
    )


def _checks(out):
    lines = out["lines"]
    return {
        "supplier": lambda w: _same_loosely(out["supplier"], w),
        "supplier_as_written": lambda w: _words(out["supplier"]) == _words(w),
        "invoice_number": lambda w: _same_loosely(out["invoice_number"], w),
        "issue_date": lambda w: out["issue_date"] == w,
        "currency": lambda w: out["currency"] == w,
        "status": lambda w: out["status"] == w,
        "total": lambda w: _same_amount(out["total"], w),
        "line_count": lambda w: len(lines) == w,
        "line_descriptions": lambda w: all(
            any(d.casefold() in line["description"].casefold() for line in lines) for d in w),
        "no_line_containing": lambda w: not any(
            d.casefold() in line["description"].casefold() for d in w for line in lines),
        "line_amounts": lambda w: all(
            any(_same_amount(line["amount"], a) for line in lines) for a in w),
        "lines": lambda w: all(_has_line(lines, item) for item in w),
    }


def grade(case, result):
    out = result.get("output")
    if out is None:
        return {"pass": False, "why": [result.get("error") or "no output"]}
    checks = _checks(out)
    want = case["expected"]
    unknown = [key for key in want if key not in checks]
    if unknown:
        raise KeyError(f"case {case['id']} names fields the grader does not check: {unknown}")
    why = [key for key in want if not checks[key](want[key])]
    return {"pass": not why, "why": why}
