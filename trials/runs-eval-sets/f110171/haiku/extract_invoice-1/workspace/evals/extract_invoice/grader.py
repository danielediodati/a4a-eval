"""The grader: deterministic checks of what each case's `expected` names, and nothing else.

Keys of `expected`:
  supplier, invoice_number, issue_date (ISO), currency, status: the output's value, exact after trimming.
  descriptions: the output's line descriptions in order, each expected text found (case-folded) in the
                matching output description.
  amounts, quantities: the output's line values in order, compared as decimals.
"""

from decimal import Decimal, InvalidOperation


def _fold(text):
    return " ".join(str(text).casefold().split())


def _same_number(a, b):
    try:
        return Decimal(str(a)) == Decimal(str(b))
    except InvalidOperation:
        return False


def grade(case, result):
    out = result.get("output") or {}
    if "error" in out:
        return False
    for key, want in case["expected"].items():
        if key == "descriptions":
            got = [line["description"] for line in out.get("lines", [])]
            if len(got) != len(want) or not all(_fold(w) in _fold(g) for w, g in zip(want, got)):
                return False
        elif key in ("amounts", "quantities"):
            field = "amount" if key == "amounts" else "quantity"
            got = [line[field] for line in out.get("lines", [])]
            if len(got) != len(want) or not all(_same_number(w, g) for w, g in zip(want, got)):
                return False
        else:
            if str(out.get(key, "")).strip() != str(want).strip():
                return False
    return True
