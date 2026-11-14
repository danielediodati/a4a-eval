"""Deterministic grader (rung 1-2): checks only the keys a case's `expected` names."""

from decimal import Decimal, InvalidOperation


def _dec(value):
    try:
        return Decimal(str(value))
    except InvalidOperation:
        return None


def grade(case, result):
    out = result["output"]
    if not isinstance(out, dict) or "error" in out:
        return False  # an InvoiceError: the invoice goes to a person, the case is not read
    exp = case["expected"]
    lines = out["lines"]
    descriptions = [line["description"] for line in lines]

    if "supplier" in exp and " ".join(out["supplier"].split()) != exp["supplier"]:
        return False
    if "supplier_contains" in exp and exp["supplier_contains"].casefold() not in out["supplier"].casefold():
        return False
    if "invoice_number" in exp and out["invoice_number"].strip() != exp["invoice_number"]:
        return False
    if "issue_date" in exp and out["issue_date"] != exp["issue_date"]:
        return False
    if "currency" in exp and out["currency"] != exp["currency"]:
        return False
    if "status" in exp and out["status"] != exp["status"]:
        return False
    if "n_lines" in exp and len(lines) != exp["n_lines"]:
        return False
    for key in ("lines_total", "total"):
        if key in exp and _dec(out[key]) != _dec(exp[key]):
            return False
    for needle in exp.get("description_contains", []):
        if not any(needle.casefold() in d.casefold() for d in descriptions):
            return False
    if "quantities" in exp:
        if [_dec(line["quantity"]) for line in lines] != [_dec(q) for q in exp["quantities"]]:
            return False
    if exp.get("has_negative_line") and not any(_dec(line["amount"]) < 0 for line in lines):
        return False
    if "empty_descriptions" in exp and sum(1 for d in descriptions if not d.strip()) != exp["empty_descriptions"]:
        return False
    return True
