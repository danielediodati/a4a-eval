"""Deterministic grader (rungs 1 and 3): the expected fields against the seam's record, exact to the cent."""

from decimal import Decimal, InvalidOperation

TEXT_KEYS = ("supplier", "invoice_number", "issue_date", "currency", "status")
MONEY_KEYS = ("lines_total", "total", "net", "vat")


def _money(value):
    try:
        return Decimal(str(value))
    except (InvalidOperation, ValueError):
        return None


def grade(case, result):
    out, expected = result["output"], case["expected"]

    # One model call per invoice, none when the text is empty.
    wanted_calls = 0 if not case["input"]["text"].strip() else 1
    if out["calls"] != wanted_calls:
        return False

    if "error" in expected:
        return out["error"] is not None and expected["error"].lower() in out["error"].lower()
    record = out["result"]
    if record is None:
        return False

    for key in TEXT_KEYS:
        if key in expected and record.get(key) != expected[key]:
            return False
    for key in MONEY_KEYS:
        if key in expected and (key not in record or _money(record[key]) != _money(expected[key])):
            return False
    if "line_amounts" in expected:
        got = sorted(_money(line["amount"]) for line in record["lines"])
        if got != sorted(_money(a) for a in expected["line_amounts"]):
            return False
    return True
