"""Grades one extract_invoice output against the facts its case names in `expected`, and nothing else.

Deterministic: each named fact is compared as the record holds it. A record the seam refused is a
failure, since the case expects a record."""

from decimal import Decimal, InvalidOperation


def _squash(text):
    """Whitespace collapsed; case and punctuation kept, since a supplier's name is checked as written."""
    return " ".join(str(text).split())


def _norm(text):
    return " ".join(str(text).casefold().split())


def _number(text):
    try:
        return Decimal(str(text))
    except InvalidOperation:
        return None


def _line_matches(line, want):
    """Whether one line of the record has every field the expected line names."""
    for key, value in want.items():
        if key == "description_any":
            if not any(_norm(word) in _norm(line["description"]) for word in value):
                return False
        elif _number(line[key]) != _number(value):
            return False
    return True


def grade(case, result):
    out, want = result["output"], case["expected"]
    if "error" in out:
        return False
    if "supplier" in want and _squash(out["supplier"]) != _squash(want["supplier"]):
        return False
    if "invoice_number" in want and _squash(out["invoice_number"]) != _squash(want["invoice_number"]):
        return False
    for key in ("issue_date", "currency", "status"):
        if key in want and out[key] != want[key]:
            return False
    if "total" in want and _number(out["total"]) != _number(want["total"]):
        return False
    if "line_count" in want and len(out["lines"]) != want["line_count"]:
        return False
    for line_want in want.get("lines_include", []):
        if not any(_line_matches(line, line_want) for line in out["lines"]):
            return False
    for word in want.get("no_line_matching", []):
        if any(_norm(word) in _norm(line["description"]) for line in out["lines"]):
            return False
    return True
