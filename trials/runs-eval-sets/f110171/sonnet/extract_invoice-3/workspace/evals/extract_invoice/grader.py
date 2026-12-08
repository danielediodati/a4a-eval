"""Reference comparison: check what case["expected"] names, and nothing else.

Keys of `expected`:
  supplier          accepted names, ignoring case, spacing and a final period
  supplier_exact    the name as written: case and punctuation count, spacing and a final period do not
  invoice_number    ignoring case and spaces
  issue_date        YYYY-MM-DD
  currency          ISO 4217 code
  amounts           every line amount, as a multiset (no line missing, none extra)
  negative_amounts  the negative line amounts, as a multiset
  total             the total
  lines_with        for each entry, a line with that `amount` (and `quantity`, if given) whose description
                    holds every word of `contains` and none of `lacks`
  missing           the field the invoice does not have: the right answer is InvoiceError naming it
"""

from decimal import Decimal


def _words(text):
    return " ".join(str(text).split()).casefold()


def _name(text):
    return _words(text).rstrip(".")


def _line_matches(line, want):
    if Decimal(line["amount"]) != Decimal(want["amount"]):
        return False
    if "quantity" in want and Decimal(line["quantity"]) != Decimal(want["quantity"]):
        return False
    description = _words(line["description"])
    return (all(_words(w) in description for w in want.get("contains", []))
            and not any(_words(w) in description for w in want.get("lacks", [])))


def grade(case, result):
    expected, output = case["expected"], result["output"]
    if "missing" in expected:
        if "error" in output:
            return expected["missing"] in output["error"]
        return {"pass": False, "confidently_wrong": True}
    if "error" in output:
        return False
    for key, want in expected.items():
        if key == "supplier":
            ok = _name(output["supplier"]) in [_name(w) for w in want]
        elif key == "supplier_exact":
            ok = " ".join(output["supplier"].split()).rstrip(".") == want.rstrip(".")
        elif key == "invoice_number":
            ok = "".join(output["invoice_number"].split()).casefold() == "".join(want.split()).casefold()
        elif key in ("issue_date", "currency"):
            ok = output[key] == want
        elif key == "total":
            ok = Decimal(output["total"]) == Decimal(want)
        elif key in ("amounts", "negative_amounts"):
            got = [Decimal(line["amount"]) for line in output["lines"]]
            if key == "negative_amounts":
                got = [a for a in got if a < 0]
            ok = sorted(got) == sorted(Decimal(a) for a in want)
        elif key == "lines_with":
            ok = all(any(_line_matches(line, w) for line in output["lines"]) for w in want)
        else:
            raise ValueError(f"unknown expected key: {key}")
        if not ok:
            return False
    return True
