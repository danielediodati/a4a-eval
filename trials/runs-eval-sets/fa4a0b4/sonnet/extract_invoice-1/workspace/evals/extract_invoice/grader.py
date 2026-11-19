"""Deterministic grader (rungs 1 and 2 of the ladder): checks only what a case's `expected` names.

Keys of `expected`:
  supplier            the supplier, compared without case, spacing or trailing punctuation
  supplier_exact      the supplier, character for character
  invoice_number      exact
  issue_date          YYYY-MM-DD
  currency            ISO code
  descriptions        each line's description, in order, compared like `supplier`
  descriptions_contain  per line, substrings its description must hold (case-insensitive)
  n_lines             the number of lines
  lines_total         the sum of the lines' amounts (computed by the seam's code)
  status              "ok" or "mismatch"
  amounts             the lines' amounts, as a multiset
  quantities          the lines' quantities, as a multiset
  blank_amounts       amounts of lines the invoice gives no description: each must have none
                      (empty, or a bare placeholder), and the line must still be there
"""

import re
from decimal import Decimal

PLACEHOLDER = re.compile(r"^(|[-–—_.*?]+|n/?a|none|no description|\(no description\)|"
                         r"unspecified|unknown|not specified|\(none\))$", re.I)


def norm(text):
    return re.sub(r"\s+", " ", str(text)).strip().strip(".,;:").casefold()


def money(values):
    return sorted(Decimal(v) for v in values)


def grade(case, result):
    out, want = result["output"], case["expected"]
    if not isinstance(out, dict) or "error" in out:
        return False  # the seam raised InvoiceError: nothing reached the ledger, the behaviour failed
    lines = out["lines"]
    checks = []
    if "supplier" in want:
        checks.append(norm(out["supplier"]) == norm(want["supplier"]))
    if "supplier_exact" in want:
        checks.append(out["supplier"] == want["supplier_exact"])
    if "invoice_number" in want:
        checks.append(out["invoice_number"] == want["invoice_number"])
    if "issue_date" in want:
        checks.append(out["issue_date"] == want["issue_date"])
    if "currency" in want:
        checks.append(out["currency"] == want["currency"])
    if "descriptions" in want:
        checks.append([norm(l["description"]) for l in lines] == [norm(d) for d in want["descriptions"]])
    if "descriptions_contain" in want:
        got = [l["description"].casefold() for l in lines]
        checks.append(len(got) == len(want["descriptions_contain"]) and all(
            all(s.casefold() in d for s in subs) for d, subs in zip(got, want["descriptions_contain"])))
    if "n_lines" in want:
        checks.append(len(lines) == want["n_lines"])
    if "lines_total" in want:
        checks.append(Decimal(out["lines_total"]) == Decimal(want["lines_total"]))
    if "status" in want:
        checks.append(out["status"] == want["status"])
    if "amounts" in want:
        checks.append(money(l["amount"] for l in lines) == money(want["amounts"]))
    if "quantities" in want:
        checks.append(money(l["quantity"] for l in lines) == money(want["quantities"]))
    if "blank_amounts" in want:
        for amount in want["blank_amounts"]:
            mine = [l for l in lines if Decimal(l["amount"]) == Decimal(amount)]
            checks.append(bool(mine) and all(PLACEHOLDER.match(l["description"].strip()) for l in mine))
    return bool(checks) and all(checks)
