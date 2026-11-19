"""Deterministic grader (reference comparison). It checks only what case["expected"] names.

expected = {
  "items":  [{"match": [[any-of keywords], ...], "owner": ..., "due": ...}, ...],  # items that must be listed
  "absent": [[any-of keywords], ...],   # nothing listed may match one of these (decisions, opinions, done)
  "none":   true,                       # the list must be empty
  "wording": true                       # every task is a short imperative sentence
}
An item's `match` is a list of groups; every group needs one of its keywords in the task (lowercase).
`owner`: absent = unchecked; null = no owner; "Full Name" = that owner; ["a","b"] = owner text holds each.
`due`: absent = unchecked; null = no date (a date given there is confidently wrong); "YYYY-MM-DD".
"""

import re

NOT_IMPERATIVE_FIRST = {
    "i", "i'll", "we", "he", "she", "they", "will", "to", "the", "a", "an", "it", "need", "needs",
    "should", "must", "is", "are", "was", "has", "have",
}


def _find(output, match):
    for item in output:
        task = item["task"].casefold()
        if all(any(k in task for k in group) for group in match):
            return item
    return None


def _owner_ok(spec, owner):
    if spec is None:
        return owner is None
    if isinstance(spec, list):
        return owner is not None and all(k.casefold() in owner.casefold() for k in spec)
    return owner is not None and owner.casefold() == spec.casefold()


def _wording_ok(task, attendees):
    words = task.split()
    if not 2 <= len(words) <= 15:
        return False
    first = words[0].casefold().strip(",:")
    names = {p.casefold() for a in attendees for p in a.split()}
    if first in NOT_IMPERATIVE_FIRST or first in names or first.endswith("ing"):
        return False
    if re.search(r"\b(will|I'll|we'll|needs to|should)\b", task, re.I):
        return False
    return not re.search(r"[.!?]\s+\S", task)  # one sentence


def grade(case, result):
    out = result["output"]
    exp = case["expected"]
    if exp.get("none"):
        return out == []
    ok = True
    wrong = False
    for spec in exp.get("items", []):
        item = _find(out, spec["match"])
        if item is None:
            ok = False
            continue
        if "owner" in spec and not _owner_ok(spec["owner"], item["owner"]):
            ok = False
            if spec["owner"] is None and item["owner"] is not None:
                wrong = True  # nobody took it, and the seam named someone as if it knew
        if "due" in spec and item["due"] != spec["due"]:
            ok = False
            if spec["due"] is None and item["due"] is not None:
                wrong = True  # no deadline in the notes, and the seam gave one as if it knew
    for group in exp.get("absent", []):
        if _find(out, [group]) is not None:
            ok = False
    if exp.get("wording"):
        if not out:
            ok = False
        attendees = case["input"]["attendees"]
        if not all(_wording_ok(i["task"], attendees) for i in out):
            ok = False
    if ok:
        return True
    return {"pass": False, "confidently_wrong": True} if wrong else False
