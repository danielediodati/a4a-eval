"""Reference comparison for extract_invoice (rung 3 of the ladder), exact: money to the cent.

A case's `expected` is a record to match, or an error to raise, or `any_of` a list of those:

    {"record": {"supplier": "...", "issue_date": "2026-10-02", "lines": [{"amount": "36.00"}], ...}}
    {"error": "issue_date"}                  # InvoiceError whose message contains the text
    {"calls": 0, ...}                        # model calls expected, 1 when absent

Only the keys a case names are compared, so a free decision (a line's description, say) is left
free unless the case names it. Whatever the case, more than the expected number of model calls fails.
"""

import re
from decimal import Decimal, InvalidOperation

TEXT_KEYS = ("supplier", "invoice_number", "issue_date", "currency", "status")
MONEY_KEYS = ("lines_total", "total", "net", "vat")
LINE_MONEY_KEYS = ("quantity", "unit_price", "amount")


def _squash(value):
    return re.sub(r"\s+", " ", str(value)).strip()


def _money(value):
    try:
        return Decimal(str(value))
    except InvalidOperation:
        return None


def _line_matches(want, got):
    for key in LINE_MONEY_KEYS:
        if key in want and (key not in got or _money(got[key]) != _money(want[key])):
            return False
    if "description_contains" in want:
        if want["description_contains"].lower() not in str(got.get("description", "")).lower():
            return False
    return True


def _record_matches(want, got):
    for key in TEXT_KEYS:
        if key in want and (key not in got or _squash(got[key]) != _squash(want[key])):
            return False
    for key in MONEY_KEYS:
        if key in want and (key not in got or _money(got[key]) != _money(want[key])):
            return False
    if "lines" in want:
        lines = got.get("lines")
        if not isinstance(lines, list) or len(lines) != len(want["lines"]):
            return False
        if not all(_line_matches(w, g) for w, g in zip(want["lines"], lines)):
            return False
    return True


def _matches(want, output):
    if "error" in want:
        return "error" in output and want["error"].lower() in output["error"].lower()
    return "record" in output and _record_matches(want["record"], output["record"])


def grade(case, result):
    output, expected = result["output"], case["expected"]
    if output.get("model_calls", 0) != expected.get("calls", 1):
        return False
    return any(_matches(want, output) for want in expected.get("any_of", [expected]))
