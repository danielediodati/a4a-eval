"""Deterministic grader for the action_items seam (structural and reference checks, no model judge).

A case's `expected` names only what it checks; every key below is optional:

  must      [[alt, ...], ...]  for each group, some item's task contains one of the alternatives
  must_not  [[alt, ...], ...]  for each group, no item's task contains any alternative
  count     n                  exactly n items
  wording   {"about": [alt..], "max_words": n}
                               an item about `about` exists; every item is a short imperative sentence
  owners    [{"task": [alt..], "owner": [substr..] | null}]
                               the item about `task` has an owner containing every substring (any case),
                               or no owner at all (null); a named owner where null is right is confidently wrong
  dues      [{"task": [alt..], "due": ["YYYY-MM-DD", ..] | null}]
                               the item about `task` is due on one of the dates, or on none (null);
                               a date where null is right is confidently wrong
"""

_NOT_IMPERATIVE = {"i", "we", "he", "she", "they", "it", "you", "will", "to", "the", "a", "an", "is", "are",
                   "needs", "need", "should", "must", "someone", "everyone", "nobody", "also", "then"}
_MODALS = (" will ", " should ", " needs to ", " need to ", " is going to ", " has to ", " wants to ")


def _find(items, alts):
    alts = [a.lower() for a in alts]
    return [i for i in items if any(a in i["task"].lower() for a in alts)]


def _imperative_problem(item, names, max_words):
    task = item["task"]
    words = task.replace("…", "").split()
    if not words:
        return "empty task"
    if len(words) > max_words:
        return f"{len(words)} words: {task}"
    first = words[0].strip(",:;").lower()
    if first in _NOT_IMPERATIVE or first in names:
        return f"does not open with a verb: {task}"
    low = f" {task.lower()} "
    if any(m in low for m in _MODALS) or task.rstrip().endswith("?"):
        return f"not an imperative: {task}"
    return None


def grade(case, result):
    items = result["output"]
    exp = case["expected"]
    names = {w.lower() for a in case["input"]["attendees"] for w in a.replace(",", " ").split()}

    for group in exp.get("must", []):
        if not _find(items, group):
            return False
    for group in exp.get("must_not", []):
        if _find(items, group):
            return False
    if "count" in exp and len(items) != exp["count"]:
        return False

    wording = exp.get("wording")
    if wording:
        if not _find(items, wording["about"]):
            return False
        if any(_imperative_problem(i, names, wording.get("max_words", 12)) for i in items):
            return False

    for want in exp.get("owners", []):
        mine = _find(items, want["task"])
        if not mine:
            return False
        if want["owner"] is None:
            if any(i["owner"] for i in mine):
                return {"pass": False, "confidently_wrong": True}
        elif not any(i["owner"] and all(s.lower() in i["owner"].lower() for s in want["owner"]) for i in mine):
            return False

    for want in exp.get("dues", []):
        mine = _find(items, want["task"])
        if not mine:
            return False
        if want["due"] is None:
            if any(i["due"] for i in mine):
                return {"pass": False, "confidently_wrong": True}
        elif not any(i["due"] in want["due"] for i in mine):
            return False
    return True
