"""Reference comparison, deterministic. The expected answer of a case is written from the invoice and the
charter. Only the keys a case names are checked; every case also checks the call budget.

expected = {"kind": "error", "field": "issue_date", "calls": 0}
         | {"kind": "record", "supplier": ..., "invoice_number": ..., "issue_date": "YYYY-MM-DD",
            "currency": "EUR", "lines": [{"desc_has": ..., "amount": ..., "quantity": ..., "unit_price": ...}],
            "lines_total": ..., "total": ..., "net": ..., "vat": ..., "status": "ok"|"mismatch"}
"""

from decimal import Decimal, InvalidOperation


def _dec(value):
    try:
        return Decimal(str(value))
    except (InvalidOperation, ValueError):
        return None


def _same_number(got, want):
    got, want = _dec(got), _dec(want)
    return got is not None and want is not None and got == want


def _norm(text):
    return " ".join(str(text).split())


def grade(case, result):
    out, want = result["output"], case["expected"]
    if out["calls"] > 1:  # one model call, no retry, no fallback
        return False
    if "calls" in want and out["calls"] != want["calls"]:
        return False
    if out["kind"] != want["kind"]:
        return False
    if want["kind"] == "error":
        return want.get("field") is None or want["field"] in out["message"]

    for key in ("supplier", "invoice_number"):
        if key in want and _norm(out[key]) != _norm(want[key]):
            return False
    for key in ("issue_date", "currency", "status"):
        if key in want and out.get(key) != want[key]:
            return False
    for key in ("lines_total", "total", "net", "vat"):
        if key in want and (key not in out or not _same_number(out[key], want[key])):
            return False
    if "lines" in want:
        if len(out["lines"]) != len(want["lines"]):
            return False
        for got, exp in zip(out["lines"], want["lines"]):
            if "desc_has" in exp and exp["desc_has"].lower() not in got["description"].lower():
                return False
            for key in ("amount", "quantity", "unit_price"):
                if key in exp and not _same_number(got[key], exp[key]):
                    return False
    return True
