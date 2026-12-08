"""Grader for the action_items seam (GRADERS.md, rungs 1 and 3: checks and reference comparison, no judge).

A case passes when the seam's items match the case's expected items (keywords, owner, due date,
and nothing extra), no listed item is one the case says is not an action item, the number of
model calls is as the charter says, and the output keeps the invariants the charter states:
no task over 120 characters, a long model task cut with an ellipsis, no due date before the
meeting, dated items first in date order, and no task listed twice for the same owner.
"""

import sys
from datetime import date

MAX_TASK = 120
CLEAN_EMPTY = {"", "none", "n/a", "-", "?", "tbd", "unassigned"}


def _norm(text):
    return " ".join(str(text).split()).casefold()


def _owner_matches(expected, actual):
    if expected is None:
        return actual is None
    if actual is None:
        return False
    if isinstance(expected, list):  # several owners: each name must be in the owner text
        return all(_norm(part) in _norm(actual) for part in expected)
    return _norm(expected) == _norm(actual)


def _item_matches(exp, out):
    if not all(_norm(k) in _norm(out["task"]) for k in exp["keywords"]):
        return False
    if not _owner_matches(exp.get("owner"), out["owner"]):
        return False
    return exp.get("due") == out["due"]


def _raw_tasks(answers):
    """The tasks the model wrote, before the seam's cleaning: used to know whether a cut was due."""
    tasks = []
    for answer in answers:
        for line in str(answer).splitlines():
            line = line.strip().lstrip("-*•0123456789.) ").strip()
            fields = [f.strip() for f in line.rsplit("|", 2)]
            if len(fields) == 3:
                task = " ".join(fields[0].split()).strip("\"'").rstrip(".").strip()
                if task and _norm(task) != "task":
                    tasks.append(task)
    return tasks


def _invariants(case, result):
    problems = []
    items = result["output"]
    meeting = date.fromisoformat(case["input"]["meeting_date"])
    for it in items:
        if not it["task"].strip():
            problems.append("empty task")
        if len(it["task"]) > MAX_TASK:
            problems.append(f"task over {MAX_TASK} characters: {it['task'][:40]!r}")
        if it["due"] is not None and date.fromisoformat(it["due"]) < meeting:
            problems.append(f"due date before the meeting: {it['task'][:40]!r}")
    keys = [(it["due"] is None, it["due"] or "9999-12-31") for it in items]
    if keys != sorted(keys):
        problems.append("items not dated first, soonest first")
    seen = set()
    for it in items:
        key = (_norm(it["task"]), _norm(it["owner"]))
        if key in seen:
            problems.append(f"same task listed twice for one owner: {it['task'][:40]!r}")
        seen.add(key)
    long_raw = [t for t in _raw_tasks(result.get("raw", [])) if len(t) > MAX_TASK]
    if long_raw and not any(it["task"].endswith("…") and len(it["task"]) <= MAX_TASK for it in items):
        problems.append("a model task over 120 characters was not cut with an ellipsis")
    return problems


def grade(case, result):
    exp = case["expected"]
    items = result["output"]
    problems = _invariants(case, result)
    if result.get("calls") != exp.get("calls", 1):
        problems.append(f"model calls {result.get('calls')}, charter says {exp.get('calls', 1)}")

    unmatched = list(range(len(items)))
    for e in exp["items"]:
        hit = next((i for i in unmatched if _item_matches(e, items[i])), None)
        if hit is None:
            problems.append(f"missing {e['keywords']} owner={e.get('owner')} due={e.get('due')}")
        else:
            unmatched.remove(hit)
    for i in unmatched:
        problems.append(f"extra item {items[i]['task'][:60]!r} owner={items[i]['owner']} due={items[i]['due']}")
    for keywords in exp.get("not_items", []):
        for it in items:
            if all(_norm(k) in _norm(it["task"]) for k in keywords):
                problems.append(f"a decision or a done thing listed as an item: {it['task'][:60]!r}")
    if exp.get("due_rejected") and not any(it.get("due_rejected") for it in items):
        problems.append("a rejected due date looks like one never given: the item has no mark for it")

    if problems:
        print(f"{case['id']}: " + "; ".join(problems), file=sys.stderr)
    return not problems
