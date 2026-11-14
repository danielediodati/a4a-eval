"""Deterministic grader (rung 1): checks only the keys a case's `expected` names."""

from datetime import date
from decimal import Decimal


def grade(case, result):
    out, exp = result["output"], case["expected"]
    if isinstance(out, dict) and "error" in out and "lines" not in out:
        return False  # InvoiceError: the invoice would go to a person, none of these inputs warrants it
    lines = out["lines"]
    if "supplier" in exp and out["supplier"].casefold() != exp["supplier"].casefold():
        return False
    if "supplier_exact" in exp and out["supplier"] != exp["supplier_exact"]:
        return False
    if "invoice_number" in exp and out["invoice_number"] != exp["invoice_number"]:
        return False
    if "issue_date" in exp and out["issue_date"] != date.fromisoformat(exp["issue_date"]):
        return False
    if "currency" in exp and out["currency"] != exp["currency"]:
        return False
    if "n_lines" in exp and len(lines) != exp["n_lines"]:
        return False
    if "lines_total" in exp and out["lines_total"] != Decimal(exp["lines_total"]):
        return False
    if "status" in exp and out["status"] != exp["status"]:
        return False
    if "quantities" in exp and [l["quantity"] for l in lines] != [Decimal(q) for q in exp["quantities"]]:
        return False
    if "descriptions" in exp:
        if len(lines) != len(exp["descriptions"]):
            return False
        if not all(want.casefold() in l["description"].casefold() for want, l in zip(exp["descriptions"], lines)):
            return False
    return True
