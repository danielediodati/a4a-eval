"""Deterministic grader (rung 1 and 3 of the ladder): reads the seam's record and checks only what the case's
`expected` names. Every check is on the typed record extract_invoice returns, amounts computed by code."""

import re
import unicodedata
from decimal import Decimal, InvalidOperation


def norm(text):
    """Unicode-normalised, whitespace collapsed; case kept."""
    return " ".join(unicodedata.normalize("NFC", str(text)).split())


def dec(value):
    try:
        return Decimal(str(value))
    except InvalidOperation:
        return None


def words(text):
    return re.findall(r"\w+", unicodedata.normalize("NFC", text).casefold())


def grade(case, result):
    expected = case["expected"]
    out = result["output"]

    if expected.get("error"):
        # The right answer is to refuse (InvoiceError): a record given as if the model knew is confidently wrong.
        if out is not None and not out["ok"]:
            return True
        return {"pass": False, "confidently_wrong": True}

    if out is None or not out["ok"]:
        return False
    record = out["record"]
    lines = record["lines"]

    if "supplier_exact" in expected and norm(record["supplier"]) != norm(expected["supplier_exact"]):
        return False
    for part in expected.get("supplier_contains", []):
        if part.casefold() not in record["supplier"].casefold():
            return False
    if "invoice_number" in expected and norm(record["invoice_number"]) != norm(expected["invoice_number"]):
        return False
    if "issue_date" in expected and record["issue_date"] != expected["issue_date"]:
        return False
    if "currency" in expected and record["currency"] != expected["currency"]:
        return False
    if "n_lines" in expected and len(lines) != expected["n_lines"]:
        return False
    if "descriptions_contain" in expected:
        wanted = expected["descriptions_contain"]
        if len(lines) < len(wanted):
            return False
        for line, part in zip(lines, wanted):
            if part is not None and part.casefold() not in line["description"].casefold():
                return False
    if "quantities" in expected:
        got = [dec(line["quantity"]) for line in lines]
        if got != [Decimal(q) for q in expected["quantities"]]:
            return False
    if "amounts" in expected:
        got = [dec(line["amount"]) for line in lines]
        if got != [Decimal(a) for a in expected["amounts"]]:
            return False
    if "lines_total" in expected and dec(record["lines_total"]) != Decimal(expected["lines_total"]):
        return False
    if "total" in expected and dec(record["total"]) != Decimal(expected["total"]):
        return False
    if "status" in expected and record["status"] != expected["status"]:
        return False
    if expected.get("descriptions_grounded"):
        # A description the invoice does not give stays empty: every word of one is a word of the invoice.
        known = set(words(case["input"]["text"]))
        for line in lines:
            if any(w not in known for w in words(line["description"])):
                return False
    return True
