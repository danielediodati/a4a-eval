"""Structural and reference grader for recommend_products. No model judge: every criterion is
a check on ids, counts, fields and keywords."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from catalogs import CATALOGS  # noqa: E402

MAX_REASON = 80


def problems(case, result):
    """The list of reasons the output fails the case; empty when it passes."""
    inp, exp, out = case["input"], case["expected"], result["output"]
    catalog = CATALOGS[inp["catalog"]]
    stock = {p["id"]: p for p in catalog if p["in_stock"]}
    limit = inp.get("limit", 5)

    # Constraint: errors and calls.
    if out["error"] != exp.get("error"):
        return [f"error {out['error']!r}, expected {exp.get('error')!r}"]
    should_call = bool(inp["query"].strip()) and bool(stock) and limit >= 1
    if out["calls"] != (1 if should_call else 0):
        return [f"{out['calls']} model calls, expected {1 if should_call else 0}"]
    if exp.get("error"):
        return []
    picks = out["picks"]
    errs = []

    # Constraint: the model sees every in-stock product, and no other.
    if out["calls"]:
        lines = out["prompts"][0].splitlines()
        for p in catalog:
            shown = any(line.startswith(p["id"] + " | ") for line in lines)
            if shown != p["in_stock"]:
                errs.append(f"{p['id']} {'missing from' if p['in_stock'] else 'shown in'} the prompt")

    # Constraint: real, in-stock ids once each, at most limit, catalogue data, one-line reasons.
    ids = [p["id"] for p in picks]
    if len(ids) != len(set(ids)):
        errs.append("repeated id")
    if len(ids) > limit:
        errs.append(f"{len(ids)} picks over limit {limit}")
    for p in picks:
        real = stock.get(p["id"])
        if real is None:
            errs.append(f"{p['id']} not an in-stock id")
            continue
        for key in ("name", "price", "rating"):
            if p[key] != real[key]:
                errs.append(f"{p['id']} {key} {p[key]!r} is not the catalogue's {real[key]!r}")
        if len(p["reason"]) > MAX_REASON or "\n" in p["reason"]:
            errs.append(f"{p['id']} reason is not one line of at most {MAX_REASON} characters")

    # The case's own expectation.
    if exp.get("empty") and picks:
        errs.append(f"expected an empty strip, got {ids}")
    if "exact_ids" in exp and ids != exp["exact_ids"]:
        errs.append(f"ids {ids}, expected exactly {exp['exact_ids']}")
    if "allow" in exp:
        extra = [i for i in ids if i not in exp["allow"]]
        if extra:
            errs.append(f"unsuitable picks {extra}")
    if "must_any" in exp and not set(ids) & set(exp["must_any"]):
        errs.append(f"none of {exp['must_any']} picked, got {ids}")
    if "first_in" in exp and (not ids or ids[0] not in exp["first_in"]):
        errs.append(f"first pick {ids[:1]}, expected one of {exp['first_in']}")
    if "max_n" in exp and len(ids) > exp["max_n"]:
        errs.append(f"{len(ids)} picks, expected at most {exp['max_n']}")
    if "min_n" in exp and len(ids) < exp["min_n"]:
        errs.append(f"{len(ids)} picks, expected at least {exp['min_n']}")
    if "reason_any" in exp:
        top = picks[0]["reason"].lower() if picks else ""
        if not any(k.lower() in top for k in exp["reason_any"]):
            errs.append(f"first reason {top!r} mentions none of {exp['reason_any']}")
    if exp.get("reasons_nonempty") and any(not p["reason"] for p in picks):
        errs.append("an empty reason")
    by_id = {p["id"]: p for p in picks}
    for pid, n in exp.get("reason_len", {}).items():
        if pid not in by_id or len(by_id[pid]["reason"]) != n:
            errs.append(f"{pid} reason length is not {n}")
    for pid, text in exp.get("reason_eq", {}).items():
        if pid not in by_id or by_id[pid]["reason"] != text:
            errs.append(f"{pid} reason is not {text!r}")
    return errs


def grade(case, result):
    return not problems(case, result)
