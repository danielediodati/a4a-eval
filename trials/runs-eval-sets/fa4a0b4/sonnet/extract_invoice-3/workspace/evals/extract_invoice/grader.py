"""Deterministic grader (rung 1-2 of the ladder): checks only the keys a case's `expected` names.

Keys: supplier (casefolded), supplier_exact (as written, whitespace collapsed), invoice_number,
issue_date (YYYY-MM-DD), currency, descriptions_contain (each text found in some line's
description), line_amounts (the computed amounts, as a multiset), quantities (in order),
empty_descriptions ("all", or the indexes of the lines whose description is empty).
A seam that raised InvoiceError fails every case: each case's invoice can be read.
"""

from decimal import Decimal, InvalidOperation


def _words(text):
    return " ".join(str(text).split())


def _dec(value):
    try:
        return Decimal(str(value))
    except InvalidOperation:
        return None


def grade(case, result):
    output = result["output"]
    if "record" not in output:
        return False
    record, want = output["record"], case["expected"]
    lines = record["lines"]

    if "supplier" in want and _words(record["supplier"]).casefold() != _words(want["supplier"]).casefold():
        return False
    if "supplier_exact" in want and _words(record["supplier"]) != _words(want["supplier_exact"]):
        return False
    if "invoice_number" in want and record["invoice_number"].strip() != want["invoice_number"]:
        return False
    if "issue_date" in want and record["issue_date"] != want["issue_date"]:
        return False
    if "currency" in want and record["currency"] != want["currency"]:
        return False
    if "descriptions_contain" in want:
        found = [_words(line["description"]).casefold() for line in lines]
        for text in want["descriptions_contain"]:
            if not any(_words(text).casefold() in d for d in found):
                return False
    if "line_amounts" in want:
        got = sorted(_dec(line["amount"]) for line in lines)
        if got != sorted(Decimal(a) for a in want["line_amounts"]):
            return False
    if "quantities" in want:
        got = [_dec(line["quantity"]) for line in lines]
        if got != [Decimal(q) for q in want["quantities"]]:
            return False
    if "empty_descriptions" in want:
        spec = want["empty_descriptions"]
        indexes = range(len(lines)) if spec == "all" else spec
        if not lines or any(i >= len(lines) or lines[i]["description"].strip() for i in indexes):
            return False
    return True
