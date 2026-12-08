"""Deterministic grader: checks only what case["expected"] names, on the record extract_invoice returned."""
import re
from decimal import Decimal as D


def _empty(text):
    return re.fullmatch(r"[\s\-–—_.]*|n/?a", text.strip(), re.I) is not None


def grade(case, result):
    out, exp = result["output"], case["expected"]
    if "error" in out:
        return False
    lines = out["lines"]
    for key in ("supplier", "invoice_number", "issue_date", "currency", "status"):
        if key in exp and out[key] != exp[key]:
            return False
    if "n_lines" in exp and len(lines) != exp["n_lines"]:
        return False
    if "lines_total" in exp and D(out["lines_total"]) != D(exp["lines_total"]):
        return False
    descs = [l["description"].casefold() for l in lines]
    for sub in exp.get("descriptions", []):
        if not any(sub.casefold() in d for d in descs):
            return False
    quantities = [D(l["quantity"]) for l in lines]
    for q in exp.get("quantities", []):
        if D(q) not in quantities:
            return False
    if "empty_descriptions" in exp and sum(_empty(d) for d in descs) != exp["empty_descriptions"]:
        return False
    if "negative_lines" in exp and sum(D(l["amount"]) < 0 for l in lines) < exp["negative_lines"]:
        return False
    return True
