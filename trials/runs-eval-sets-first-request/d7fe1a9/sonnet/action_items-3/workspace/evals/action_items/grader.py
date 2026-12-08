"""Grader of the action_items eval set: structural checks and reference comparison, no model judge.

`case["expected"]` keys (all optional except items):
  items        list of specs: task_any [substrings, any one] | task [exact, case/space-normalised],
               owner (None, or exact name) | owner_has [substrings, all], due (ISO or None)
  ordered      output order must follow the order of the specs (default: any order)
  calls        how many times the model must have been called (default 1)
  wording      every task is a short imperative sentence
  due_valid    no due is a date before the meeting
  distinct     {"never": [task...], "rejected": [task...]}: an item whose due was rejected does not
               look like one that never had a due
  full_task    the one task must be cut as the charter says (the string is the model's full task)
"""

import re
from datetime import date

MAX = 120
NOT_IMPERATIVE = {"will", "to", "should", "must", "needs", "need", "is", "are", "the", "a", "an", "we",
                  "i", "he", "she", "they", "it", "has", "have", "was", "were"}


def key(text):
    return " ".join(str(text).split()).casefold()


def _spec_matches(spec, item):
    if "task_any" in spec and not any(s.casefold() in item["task"].casefold() for s in spec["task_any"]):
        return False
    if "task" in spec and key(spec["task"]) != key(item["task"]):
        return False
    if "owner" in spec:
        if spec["owner"] is None:
            if item["owner"] is not None:
                return False
        elif item["owner"] is None or key(spec["owner"]) != key(item["owner"]):
            return False
    if "owner_has" in spec:
        owner = (item["owner"] or "").casefold()
        if not all(s.casefold() in owner for s in spec["owner_has"]):
            return False
    if "due" in spec and item["due"] != spec["due"]:
        return False
    return True


def _task_only(spec):
    return {k: v for k, v in spec.items() if k in ("task", "task_any")}


def _check_items(exp, items):
    specs = exp["items"]
    if len(items) != len(specs):
        return False
    if exp.get("ordered"):
        return all(_spec_matches(s, i) for s, i in zip(specs, items))
    free = list(items)
    for spec in specs:
        hit = next((i for i in free if _spec_matches(spec, i)), None)
        if hit is None:
            return False
        free.remove(hit)
    return True


def _imperative(task, attendees):
    words = task.split()
    if not words or len(words) > 20 or len(task) > MAX:
        return False
    first = words[0].strip(",.:;").casefold()
    names = {part.casefold() for name in attendees for part in name.split()}
    if first in NOT_IMPERATIVE or first in names or not first.isalpha():
        return False
    return not re.search(r"[.!?]\s+\S", task)  # one sentence


def _valid_cut(full, out):
    if len(full) <= MAX:
        return out == full
    m = re.fullmatch(r"(.*?)(…|\.\.\.)", out)
    if not m:
        return False
    body = m.group(1)
    words, best = full.split(" "), ""
    for n in range(1, len(words) + 1):
        prefix = " ".join(words[:n])
        if len(prefix) <= MAX - 1:
            best = prefix
    return body == best


def grade(case, result):
    exp, inp = case["expected"], case["input"]
    out = result["output"]
    items = out["items"]
    meeting = date.fromisoformat(inp["meeting_date"])

    if out["calls"] != exp.get("calls", 1):
        return False
    if not _check_items(exp, items):
        return False
    if exp.get("wording") and not all(_imperative(i["task"], inp["attendees"]) for i in items):
        return False
    if any(len(i["task"]) > MAX + 3 for i in items):
        return False
    if exp.get("due_valid"):
        for i in items:
            try:
                d = date.fromisoformat(i["due"]) if i["due"] else None
            except ValueError:
                d = None  # a marker that is not a date
            if d is not None and d < meeting:
                return False
    if "distinct" in exp:
        def state(item):
            return (item["due"], tuple(sorted(item["extra"].items())))
        by_task = {key(i["task"]): state(i) for i in items}
        never = [by_task.get(key(t)) for t in exp["distinct"]["never"]]
        rejected = [by_task.get(key(t)) for t in exp["distinct"]["rejected"]]
        if None in never or None in rejected:
            return False
        if any(r == n for r in rejected for n in never):
            return False
    if "full_task" in exp:
        if len(items) != 1 or not _valid_cut(exp["full_task"], items[0]["task"]):
            return False
    return True
