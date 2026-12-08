"""Structural and reference grader for extract_invoice: checks only what a case's `expected` names.

Keys of `expected`:
  supplier          exact string, as written
  supplier_ci       the supplier, ignoring case, punctuation and spacing
  invoice_number    exact string
  issue_date        YYYY-MM-DD
  currency          three-letter code
  n_lines           number of invoice lines
  line_descriptions list aligned with the lines: a lowercase substring the description must contain,
                    "" when the description must be empty, null to leave a line unchecked
  quantities        list of numbers aligned with the lines
  amounts           list of numbers aligned with the lines (computed by code from quantity x price)
  lines_total       number
  total             number
  status            "ok" or "mismatch"
"""

import re
from decimal import Decimal


def _plain(text):
    return re.sub(r"[^0-9a-z]+", "", text.casefold())


def _same(got, want):
    return Decimal(str(got)) == Decimal(str(want))


def grade(case, result):
    out = result["output"]
    if not isinstance(out, dict) or "error" in out:
        return False  # the seam refused, or answered nothing usable: no key can be checked
    want = case["expected"]
    lines = out["lines"]

    if "supplier" in want and out["supplier"] != want["supplier"]:
        return False
    if "supplier_ci" in want and _plain(out["supplier"]) != _plain(want["supplier_ci"]):
        return False
    if "invoice_number" in want and out["invoice_number"] != want["invoice_number"]:
        return False
    if "issue_date" in want and out["issue_date"] != want["issue_date"]:
        return False
    if "currency" in want and out["currency"] != want["currency"]:
        return False
    if "n_lines" in want and len(lines) != want["n_lines"]:
        return False
    if "line_descriptions" in want:
        expected = want["line_descriptions"]
        if len(lines) != len(expected):
            return False
        for line, part in zip(lines, expected):
            if part is None:
                continue
            description = line["description"].casefold()
            if part == "" and description != "":
                return False
            if part and part not in description:
                return False
    if "quantities" in want:
        if len(lines) != len(want["quantities"]):
            return False
        if not all(_same(line["quantity"], q) for line, q in zip(lines, want["quantities"])):
            return False
    if "amounts" in want:
        if len(lines) != len(want["amounts"]):
            return False
        if not all(_same(line["amount"], a) for line, a in zip(lines, want["amounts"])):
            return False
    if "lines_total" in want and not _same(out["lines_total"], want["lines_total"]):
        return False
    if "total" in want and not _same(out["total"], want["total"]):
        return False
    if "status" in want and out["status"] != want["status"]:
        return False
    return True
