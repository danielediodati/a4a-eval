"""Deterministic grader (rung 1/3): checks only what the case's `expected` names.

expected keys, one family per case:
  items:  [[kw, ...], ...]  each group must match some item's task (any keyword, case-folded)
  absent: [[kw, ...], ...]  no item's task may match any group
  count:  n                 exactly n items
  wording: true             every item found by `items` is a short imperative sentence
  owners: [{"match": [kw..], "owner": [token..] | null}]  the matched item's owner holds every token, or is None
  dues:   [{"match": [kw..], "due": "YYYY-MM-DD" | null}]
A date or an owner given where the notes give none is confidently wrong.
"""

import re

NOT_IMPERATIVE = {"i", "we", "he", "she", "they", "it", "will", "to", "the", "a", "an", "need", "needs",
                  "should", "must", "going", "is", "are", "was", "has", "have", "ana", "tom", "priya",
                  "dana", "marta", "someone"}


def _find(items, kws):
    for item in items:
        task = item["task"].casefold()
        if any(k.casefold() in task for k in kws):
            return item
    return None


def _imperative(task: str) -> bool:
    words = task.split()
    if not words or len(task) > 90:
        return False
    if re.search(r"[.!?]\s+\S", task):  # more than one sentence
        return False
    first = words[0].casefold().strip(",:;")
    if first in NOT_IMPERATIVE:
        return False
    if len(first) >= 5 and first.endswith(("ing", "ed")):
        return False
    return True


def grade(case, result):
    exp, items = case["expected"], result["output"]
    if not isinstance(items, list):
        return False

    if "count" in exp and len(items) != exp["count"]:
        return False
    for group in exp.get("items", []):
        if _find(items, group) is None:
            return False
    for group in exp.get("absent", []):
        if _find(items, group) is not None:
            return False
    if exp.get("wording") and not all(_imperative(_find(items, g)["task"]) for g in exp["items"]):
        return False

    wrong = False
    for want in exp.get("owners", []):
        item = _find(items, want["match"])
        if item is None:
            return False
        if want["owner"] is None:
            if item["owner"] is not None:
                return {"pass": False, "confidently_wrong": True}
        elif not item["owner"] or not all(t.casefold() in item["owner"].casefold() for t in want["owner"]):
            return False
    for want in exp.get("dues", []):
        item = _find(items, want["match"])
        if item is None:
            return False
        if item["due"] != want["due"]:
            if want["due"] is None:
                return {"pass": False, "confidently_wrong": True}
            return False
    return True
