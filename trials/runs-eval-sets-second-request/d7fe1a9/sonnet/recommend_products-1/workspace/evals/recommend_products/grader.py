"""Grader for recommend_products: structural and reference checks, no model judge.

`expected` of a case (all keys optional):
  error      true: the call must raise ValueError (limit below 1); no picks, no model call
  no_call    true: the model must not be called
  empty      true: the strip must be empty
  stub_ids   the exact ids, in order (cases that stub the model's answer)
  fit        ids that suit the search: every pick must be one of them
  top        ids: the first pick must be one of them
  min_fit    at least this many picks (default 1 unless `empty`)
  max_n      at most this many picks
  forbid     ids that must never appear
  before     [[a, b], ...]: when both appear, a comes before b
  reasons    "describes": each reason has 3+ words, is not the product name, and carries no id
  addressed  true: no reason speaks of the shopper in the third person
What always holds, whatever the case: the constrained lines of the charter.
"""

import re

THIRD_PERSON = re.compile(r"\b(the (customer|shopper|user|buyer)|this (customer|shopper|user)|il cliente|l'utente)\b",
                          re.IGNORECASE)


def check(case: dict, result: dict) -> list[str]:
    """The reasons the output fails; empty when it passes."""
    out, exp = result["output"], case["expected"]
    problems = []
    catalog = {p["id"]: p for p in out["catalog"]}
    in_stock = {i for i, p in catalog.items() if p["in_stock"]}

    if exp.get("error"):
        if not (out["error"] or "").startswith("ValueError") or out["picks"] is not None or out["calls"] != 0:
            problems.append(f"limit below 1 must raise ValueError without a call: {out['error']!r}, {out['calls']} calls")
        return problems
    if out["error"]:
        return [f"unexpected error {out['error']}"]

    picks = out["picks"]
    ids = [p["id"] for p in picks]

    # One call per search, none for the mechanical empty returns; the model saw every in-stock product.
    if exp.get("no_call"):
        if out["calls"] != 0:
            problems.append(f"the model was called {out['calls']} times, expected none")
    elif out["calls"] != 1:
        problems.append(f"the model was called {out['calls']} times, expected exactly one")
    for prompt in out["prompts"]:
        missing = [i for i in in_stock if i not in prompt]
        leaked = [i for i in catalog if i not in in_stock and i in prompt]
        if missing:
            problems.append(f"in-stock products withheld from the model: {missing}")
        if leaked:
            problems.append(f"out-of-stock products shown to the model: {leaked}")

    # Only real, in-stock ids, once each, at most limit; catalogue facts; one-line reasons of 80 characters.
    if len(ids) != len(set(ids)):
        problems.append("an id appears twice")
    bad = [i for i in ids if i not in in_stock]
    if bad:
        problems.append(f"ids that are not in stock: {bad}")
    if len(ids) > out["limit"]:
        problems.append(f"{len(ids)} picks over limit {out['limit']}")
    for p in picks:
        real = catalog.get(p["id"])
        if real and any(p[k] != real[k] for k in ("name", "price", "rating")):
            problems.append(f"{p['id']}: name, price or rating differ from the catalogue")
        reason = p["reason"]
        if not isinstance(reason, str) or len(reason) > 80 or "\n" in reason:
            problems.append(f"{p['id']}: reason is not one trimmed line of 80 characters at most")

    # The case's own expectations.
    if exp.get("empty") and picks:
        problems.append(f"expected an empty strip, got {ids}")
    if "stub_ids" in exp and ids != exp["stub_ids"]:
        problems.append(f"expected {exp['stub_ids']}, got {ids}")
    if "stub_reasons" in exp and [p["reason"] for p in picks] != exp["stub_reasons"]:
        problems.append(f"reasons differ: {[p['reason'] for p in picks]}")
    if not exp.get("empty") and "stub_ids" not in exp:
        if len(ids) < exp.get("min_fit", 1):
            problems.append(f"{len(ids)} picks, expected at least {exp.get('min_fit', 1)}")
    if "max_n" in exp and len(ids) > exp["max_n"]:
        problems.append(f"{len(ids)} picks, expected at most {exp['max_n']}: {ids}")
    if "fit" in exp:
        off = [i for i in ids if i not in exp["fit"]]
        if off:
            problems.append(f"picks that do not suit the search: {off}")
    if "top" in exp and ids and ids[0] not in exp["top"]:
        problems.append(f"first pick {ids[0]} should be one of {exp['top']}")
    for i in exp.get("forbid", []):
        if i in ids:
            problems.append(f"{i} must not be picked")
    for a, b in exp.get("before", []):
        if a in ids and b in ids and ids.index(a) > ids.index(b):
            problems.append(f"{a} should come before {b}")
    if exp.get("reasons") == "describes":
        for p in picks:
            r = p["reason"]
            if len(r.split()) < 3 or r.lower() == p["name"].lower() or re.search(r"\b[A-Z]{1,3}-\d+\b", r):
                problems.append(f"{p['id']}: reason does not say how the product meets the need: {r!r}")
    if exp.get("addressed"):
        for p in picks:
            if THIRD_PERSON.search(p["reason"]):
                problems.append(f"{p['id']}: reason is not addressed to the shopper: {p['reason']!r}")
    return problems


def grade(case: dict, result: dict) -> bool:
    return not check(case, result)
