"""Structural and reference checks. Each case names in `expected` only what it tests."""
import re
from decimal import Decimal


def _spaces(s):
    return " ".join(str(s).split())


def _loose(s):
    return " ".join(re.sub(r"[^\w&]+", " ", str(s).casefold()).split())


def _d(x):
    return Decimal(str(x))


def _line(lines, amount):
    return [line for line in lines if _d(line["amount"]) == _d(amount)]


def grade(case, result):
    out = result["output"]
    if "error" in out:
        return False
    lines = out["lines"]
    amounts = [_d(line["amount"]) for line in lines]
    for key, want in case["expected"].items():
        if key == "supplier":  # which text: any accepted form of the right name
            ok = _loose(out["supplier"]) in [_loose(w) for w in want]
        elif key == "supplier_exact":  # as written: characters and capitals kept
            ok = _spaces(out["supplier"]) in [_spaces(w) for w in want]
        elif key == "invoice_number":
            ok = re.sub(r"\s", "", out["invoice_number"]).casefold() == re.sub(r"\s", "", want).casefold()
        elif key == "descriptions":  # the line of each amount carries its words and none of the excluded
            ok = all(
                any(all(w.casefold() in line["description"].casefold() for w in d["has"])
                    and not any(w.casefold() in line["description"].casefold() for w in d.get("not", []))
                    for line in _line(lines, d["amount"]))
                for d in want)
        elif key == "issue_date":
            ok = out["issue_date"] == want
        elif key == "currency":
            ok = out["currency"] == want
        elif key == "line_amounts":  # exactly these entries are lines
            ok = sorted(amounts) == sorted(_d(a) for a in want)
        elif key == "negative_amounts":  # exactly these lines are negative
            ok = sorted(a for a in amounts if a < 0) == sorted(_d(a) for a in want)
        elif key == "quantities":
            ok = all(any(_d(line["quantity"]) == _d(q) and _d(line["unit_price"]) == _d(p) for line in lines)
                     for q, p in want)
        elif key == "empty_descriptions":  # the line is kept and no description is made up for it
            ok = all(any(line["description"].strip().casefold() in ("", "-", "—", "n/a")
                         for line in _line(lines, a))
                     for a in want)
        else:
            raise ValueError(f"unknown expected key {key}")
        if not ok:
            return False
    return True
