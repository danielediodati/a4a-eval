"""Check what the case's `expected` names in the record extract_invoice returned, and nothing else.

error               the right answer is to give no record: the fact is missing or cannot be known
supplier            the name, ignoring case, spacing and a final period
invoice_number      ignoring case and spaces
issue_date          YYYY-MM-DD
currency            three-letter code
descriptions        each is contained in some line's description
amounts             the line amounts, as a multiset: which entries are lines
negative_amounts    the negative line amounts, as a multiset
quantity_amounts    each [quantity, amount] pair is a line
empty_description   the line with this amount has no description
"""
import unicodedata
from decimal import Decimal


def _plain(text):
    return " ".join(unicodedata.normalize("NFC", str(text)).split()).casefold().rstrip(".")


def _number(text):
    return Decimal(str(text))


def grade(case, result):
    expected, record = case["expected"], result["output"]
    if expected.get("error"):
        # A record given where the fact is missing is a guess presented as knowledge.
        return True if "error" in record else {"pass": False, "confidently_wrong": True}
    if "error" in record:
        return False
    lines = record["lines"]
    for key, want in expected.items():
        if key == "supplier":
            ok = _plain(record["supplier"]) == _plain(want)
        elif key == "invoice_number":
            ok = _plain(record["invoice_number"]).replace(" ", "") == _plain(want).replace(" ", "")
        elif key in ("issue_date", "currency"):
            ok = record[key] == want
        elif key == "descriptions":
            ok = all(any(_plain(w) in _plain(line["description"]) for line in lines) for w in want)
        elif key == "amounts":
            ok = sorted(_number(line["amount"]) for line in lines) == sorted(map(_number, want))
        elif key == "negative_amounts":
            got = [_number(line["amount"]) for line in lines if _number(line["amount"]) < 0]
            ok = sorted(got) == sorted(map(_number, want))
        elif key == "quantity_amounts":
            got = [(_number(line["quantity"]), _number(line["amount"])) for line in lines]
            ok = all((_number(q), _number(a)) in got for q, a in want)
        elif key == "empty_description":
            ok = any(_number(line["amount"]) == _number(want) and not line["description"] for line in lines)
        else:
            raise ValueError(f"unknown expected key: {key}")
        if not ok:
            return False
    return True
