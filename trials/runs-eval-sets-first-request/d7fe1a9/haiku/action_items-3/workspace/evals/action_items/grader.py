"""Grader for the action_items seam: deterministic checks against the expected items of each case.

A case's `expected` is:
    calls:      how many model calls the seam must make (1 for notes, 0 for empty notes)
    items:      the action items, in any order, each as
                  task_has: words the task must contain (case-insensitive)
                  owner:    null (no owner), a name, or a list of names the owner must contain
                  due:      "YYYY-MM-DD" or null
    imperative: optional, true when each task must read as a short imperative (a heuristic)

Universal checks apply to every case: a task is at most 120 characters, no two items share a task and
an owner, and dated items come first, soonest first.
"""

import re

MAX_TASK_CHARS = 120
NOT_IMPERATIVE_FIRST_WORDS = {
    "we", "they", "he", "she", "it", "i", "you", "someone", "nobody", "there",
    "ana", "tom", "priya", "marta", "will", "is", "are", "has", "was", "the", "a", "an",
}


def _norm(text) -> str:
    return " ".join(str(text).split()).casefold()


def _owner_ok(expected, actual) -> bool:
    if expected is None:
        return actual is None
    if actual is None:
        return False
    names = [expected] if isinstance(expected, str) else expected
    return all(_norm(name) in _norm(actual) for name in names)


def _matches(exp: dict, item: dict) -> bool:
    if not all(word.casefold() in item["task"].casefold() for word in exp.get("task_has", [])):
        return False
    if not _owner_ok(exp.get("owner"), item["owner"]):
        return False
    return item["due"] == exp.get("due")


def grade(case: dict, result: dict) -> bool:
    expected = case["expected"]
    items = result["output"]
    if result.get("calls") != expected.get("calls", 1):
        return False

    # Universal checks.
    if any(not item["task"] or len(item["task"]) > MAX_TASK_CHARS for item in items):
        return False
    keys = [(_norm(item["task"]), _norm(item["owner"])) for item in items]
    if len(set(keys)) != len(keys):
        return False
    dues = [item["due"] for item in items]
    dated = [d for d in dues if d is not None]
    if dues[: len(dated)] != dated or dated != sorted(dated):
        return False

    # The expected items: same count, each matched to a different output item.
    wanted = expected.get("items", [])
    if len(items) != len(wanted):
        return False
    free = list(items)
    for exp in wanted:
        hit = next((item for item in free if _matches(exp, item)), None)
        if hit is None:
            return False
        free.remove(hit)

    if expected.get("imperative"):
        for item in items:
            first = re.split(r"\s+", item["task"].strip())[0].casefold().strip(".,;:!?\"'")
            if first in NOT_IMPERATIVE_FIRST_WORDS:
                return False
    return True
