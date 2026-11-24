"""Structural and reference grader for extract_invoice. It checks only what a case's `expected` names.

expected keys (all optional):
  supplier, invoice_number, issue_date, currency   exact match (whitespace collapsed)
  total                                            decimal equality
  status                                           "ok" or "mismatch"
  n_lines                                          number of lines
  descriptions_contain                             each text is inside some line description (casefold)
  has_line                                         some line matches every key given: quantity, unit_price, amount
                                                   (decimal equality) and match (text in its description)
  empty_description_for_unit_price                 the line with this unit price has an empty description
  error                                            true when the seam must raise InvoiceError
"""

from decimal import Decimal, InvalidOperation


def _same(a, b):
    return " ".join(str(a).split()) == " ".join(str(b).split())


def _dec(value):
    try:
        return Decimal(str(value))
    except InvalidOperation:
        return None


def _line_matches(line, want):
    for key, value in want.items():
        if key == "match":
            if str(value).casefold() not in line["description"].casefold():
                return False
        elif _dec(line[key]) != _dec(value):
            return False
    return True


def grade(case, result):
    expected = case["expected"]
    output = result["output"]
    if expected.get("error"):
        return "error" in output
    if "error" in output:
        return False
    record = output["record"]
    lines = record["lines"]

    for key in ("supplier", "invoice_number", "issue_date", "currency"):
        if key in expected and not _same(record[key], expected[key]):
            return False
    if "total" in expected and _dec(record["total"]) != _dec(expected["total"]):
        return False
    if "status" in expected and record["status"] != expected["status"]:
        return False
    if "n_lines" in expected and len(lines) != expected["n_lines"]:
        return False
    for text in expected.get("descriptions_contain", []):
        if not any(text.casefold() in line["description"].casefold() for line in lines):
            return False
    if "has_line" in expected and not any(_line_matches(line, expected["has_line"]) for line in lines):
        return False
    if "empty_description_for_unit_price" in expected:
        price = _dec(expected["empty_description_for_unit_price"])
        mine = [line for line in lines if _dec(line["unit_price"]) == price]
        if not mine or any(line["description"].strip() for line in mine):
            return False
    return True
