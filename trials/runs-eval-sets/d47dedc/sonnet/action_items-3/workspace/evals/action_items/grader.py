"""Deterministic grader (rung 1/3) for the action_items seam: it checks only what `expected` names.

expected = {
  "items": [ {"task_has": [kw, ...],      # locates the item: any keyword in its task, case-folded
              "owner": [sub, ...] | None, # all substrings in the owner string; None = no owner
              "owner_not": [sub, ...],    # none of these in the owner string
              "due": "YYYY-MM-DD" | None,
              "imperative": true,         # the task reads as a short imperative sentence
              "max_task_chars": n}, ... ],
  "absent": [kw, ...],                    # no task may contain any of these
  "max_items": n                          # no more than n items in all
}
"""

import re

_NOT_A_VERB_START = {
    "we", "i", "he", "she", "they", "it", "will", "to", "the", "a", "an", "is", "are", "was", "has", "have",
    "should", "must", "needs", "need", "going", "agreed", "promised", "offered", "his", "her", "their",
}
_ING_ED_OK = {"bring", "feed", "embed", "proceed", "speed", "need", "seed", "shed", "weed", "bed"}


def _has(text, words):
    t = (text or "").casefold()
    return any(w.casefold() in t for w in words)


def _imperative(task, names, limit):
    words = task.split()
    if not words or len(task) > limit:
        return False
    first = re.sub(r"\W", "", words[0]).casefold()
    if first in _NOT_A_VERB_START or first in names:
        return False
    if (first.endswith("ing") or first.endswith("ed")) and first not in _ING_ED_OK:
        return False
    low = " " + task.casefold() + " "
    if any(m in low for m in (" will ", " should ", " is going to ", " needs to ", " promised ", " has to ")):
        return False
    return not task.rstrip().endswith("?") and len(re.findall(r"[.!?](?:\s|$)", task)) <= 1


def grade(case, result):
    exp = case["expected"]
    out = result["output"]
    if not isinstance(out, list):
        return False
    attendees = case["input"]["attendees"]
    names = {p.casefold() for a in attendees for p in a.split()}
    for spec in exp.get("items", []):
        for o in spec.get("owner") or []:
            names.add(o.casefold())

    if "max_items" in exp and len(out) > exp["max_items"]:
        return False
    for kw in exp.get("absent", []):
        if any(_has(i["task"], [kw]) for i in out):
            return False

    used = set()
    confident = False
    ok = True
    for spec in exp.get("items", []):
        found = next((n for n, i in enumerate(out) if n not in used and _has(i["task"], spec["task_has"])), None)
        if found is None:
            ok = False
            continue
        used.add(found)
        item = out[found]
        if "owner" in spec:
            want = spec["owner"]
            got = item["owner"]
            if want is None:
                if got is not None:
                    ok, confident = False, True  # an owner invented where nobody took the task
            elif got is None or not all(w.casefold() in got.casefold() for w in want):
                ok = False
            if spec.get("owner_not") and got and _has(got, spec["owner_not"]):
                ok = False
        if "due" in spec:
            if item["due"] != spec["due"]:
                ok = False
                if spec["due"] is None and item["due"] is not None:
                    confident = True  # a date invented where the notes gave none
        if spec.get("imperative") and not _imperative(item["task"], names, spec.get("max_task_chars", 100)):
            ok = False
    if ok:
        return True
    return {"pass": False, "confidently_wrong": confident}
