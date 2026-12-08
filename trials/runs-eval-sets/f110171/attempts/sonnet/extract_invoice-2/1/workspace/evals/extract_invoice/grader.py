"""Deterministic grader: checks only what a case's `expected` names."""

from decimal import Decimal


def _text(value):
    return " ".join(str(value).split()).casefold().rstrip(",;")


def _amounts(record):
    # Zero-value rows may be reported or not: the charter allows either.
    return sorted(Decimal(l["amount"]) for l in record["lines"] if Decimal(l["amount"]) != 0)


def _check(key, want, record):
    if key in ("issue_date", "currency"):
        return record[key] == want
    if key == "invoice_number":
        return _text(record[key]).lstrip("#") in [_text(w) for w in want]
    if key == "supplier":  # any of the accepted spellings, whole
        return _text(record[key]).rstrip(".") in [_text(w).rstrip(".") for w in want]
    if key == "amounts":  # which entries are lines, with their signs
        return _amounts(record) == sorted(Decimal(w) for w in want)
    if key == "quantities":  # (quantity, unit price) of each line
        got = sorted((Decimal(l["quantity"]), Decimal(l["unit_price"])) for l in record["lines"])
        return got == sorted((Decimal(q), Decimal(p)) for q, p in want)
    if key == "descriptions":  # per line, found by its amount: words it must and must not hold
        for item in want:
            found = [l for l in record["lines"] if Decimal(l["amount"]) == Decimal(item["amount"])]
            if len(found) != 1:
                return False
            said = _text(found[0]["description"])
            if any(_text(w) not in said for w in item.get("has", [])):
                return False
            if any(_text(w) in said for w in item.get("lacks", [])):
                return False
        return True
    raise ValueError(f"unknown expectation {key}")


def grade(case, result):
    record, expected = result["output"], case["expected"]
    if "error_names" in expected:  # the fact is missing: the right answer is to send it to a person
        if "error" in record:
            return expected["error_names"] in record["error"]
        return {"pass": False, "confidently_wrong": True}
    if "error" in record:
        return False
    return all(_check(key, want, record) for key, want in expected.items())
