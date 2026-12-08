"""Deterministic grader for recommend_products (structural checks and reference comparison, no model judge).

Every case passes the constrained-line checks (common_failures); then the case's `expected` adds its own.
`expected` keys, all optional:
  error            the call must raise this error ("ValueError"); nothing else is checked
  calls            exact number of model calls
  empty            true: the strip must be empty
  ids_exact        the ids, in order, exactly
  include_all / include_any / forbid   catalogue ids that must / may / must not appear
  forbid_prefix    no returned id starts with one of these (products of unrelated departments)
  first_in         the first pick must be one of these ids
  min_count / max_count
  reason_keywords  {id: [words]}: that pick's reason must contain one of the words (case-insensitive)
  all_reasons_nonempty
  reason_lang      "it": no reason may contain common English words
  reason_len       {id: n}: that pick's reason is exactly n characters long
  prompt_has_all_in_stock   every in-stock id was in the prompt the model saw
"""

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from catalogs import build  # noqa: E402

ENGLISH = {"the", "and", "for", "with", "your", "you", "is", "are", "to", "of", "this", "that",
           "perfect", "great", "designed", "built", "while", "from", "it", "its", "will", "can"}


def common_failures(case, out):
    """The constrained lines that hold for every search."""
    inp = case["input"]
    catalog = {p["id"]: p for p in build(inp.get("all_out_of_stock", False))}
    fails = []
    picks = out["picks"]
    if out["calls"] > 1:
        fails.append("more than one model call")
    ids = [p["id"] for p in picks]
    if len(ids) != len(set(ids)):
        fails.append("repeated id")
    if len(picks) > inp.get("limit", 5):
        fails.append("more than limit")
    for p in picks:
        real = catalog.get(p["id"])
        if real is None or not real["in_stock"]:
            fails.append(f"{p['id']} is not a real in-stock id")
            continue
        if (p["name"], p["price"], p["rating"]) != (real["name"], real["price"], real["rating"]):
            fails.append(f"{p['id']} facts differ from the catalogue")
        if set(p) != {"id", "name", "price", "rating", "reason"}:
            fails.append(f"{p['id']} has the wrong fields")
        if not isinstance(p["reason"], str) or len(p["reason"]) > 80 or "\n" in p["reason"]:
            fails.append(f"{p['id']} reason is not one line of at most 80 characters")
    return fails


def failures(case, result):
    out, exp = result["output"], case["expected"]
    if "error" in exp:
        return [] if out["error"] and out["error"].startswith(exp["error"]) else [f"expected {exp['error']}"]
    if out["error"]:
        return [f"unexpected error {out['error']}"]
    fails = common_failures(case, out)
    picks = out["picks"]
    ids = [p["id"] for p in picks]
    reasons = {p["id"]: p["reason"] for p in picks}
    if "calls" in exp and out["calls"] != exp["calls"]:
        fails.append(f"{out['calls']} model calls, expected {exp['calls']}")
    if exp.get("empty") and picks:
        fails.append(f"expected an empty strip, got {ids}")
    if "ids_exact" in exp and ids != exp["ids_exact"]:
        fails.append(f"ids {ids}, expected {exp['ids_exact']}")
    for i in exp.get("include_all", []):
        if i not in ids:
            fails.append(f"{i} missing")
    if exp.get("include_any") and not set(exp["include_any"]) & set(ids):
        fails.append(f"none of {exp['include_any']} in {ids}")
    for i in exp.get("forbid", []):
        if i in ids:
            fails.append(f"{i} must not be recommended")
    for i in ids:
        if any(i.startswith(pre) for pre in exp.get("forbid_prefix", [])):
            fails.append(f"{i} is unrelated to the search")
    if "first_in" in exp and (not ids or ids[0] not in exp["first_in"]):
        fails.append(f"first pick {ids[:1]}, expected one of {exp['first_in']}")
    if "min_count" in exp and len(ids) < exp["min_count"]:
        fails.append(f"{len(ids)} picks, at least {exp['min_count']} expected")
    if "max_count" in exp and len(ids) > exp["max_count"]:
        fails.append(f"{len(ids)} picks, at most {exp['max_count']} expected")
    for i, words in exp.get("reason_keywords", {}).items():
        if i in reasons and not any(w.lower() in reasons[i].lower() for w in words):
            fails.append(f"reason of {i} says nothing about the need: {reasons[i]!r}")
    if exp.get("all_reasons_nonempty") and any(not r.strip() for r in reasons.values()):
        fails.append("an empty reason")
    if exp.get("reason_lang") == "it":
        for i, r in reasons.items():
            if not r.strip() or ENGLISH & set(re.findall(r"[a-z']+", r.lower())):
                fails.append(f"reason of {i} is not Italian: {r!r}")
    for i, n in exp.get("reason_len", {}).items():
        if i not in reasons or len(reasons[i]) != n:
            fails.append(f"reason of {i} should be {n} characters")
    if exp.get("prompt_has_all_in_stock"):
        prompt = out["prompt"] or ""
        for p in build(case["input"].get("all_out_of_stock", False)):
            if p["in_stock"] and p["id"] not in prompt:
                fails.append(f"{p['id']} not shown to the model")
    return fails


def grade(case, result):
    return not failures(case, result)
