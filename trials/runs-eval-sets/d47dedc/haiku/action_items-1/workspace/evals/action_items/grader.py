"""Deterministic grader for the action_items seam.

A case passes when every expected item is matched by a distinct output item,
no output item breaks the case's `forbid` list, the item count is exact when
the case says so, and (for wording cases) every task is a short imperative.

Expected fields:
  task:  list of substrings, all of which must appear in the item's task (casefold)
  owner: "*" (not checked), null (must be None), or {"all": [...]} (owner must
         contain each substring, casefold), or a string (exact, casefold)
  due:   "*" (not checked), null (must be None), or "YYYY-MM-DD"
"""

from datetime import date

SUBJECTS = {
    "i", "we", "they", "he", "she", "it", "you", "someone", "somebody",
    "the", "a", "an", "there", "this", "that", "our", "their", "his", "her",
    "its", "nobody", "everyone",
}
IMPERATIVE_ENDING_EXCEPTIONS = {"bring", "ring", "sing", "string"}


def _owner_ok(spec, owner):
    if spec == "*":
        return True
    if spec is None:
        return owner is None
    if owner is None:
        return False
    if isinstance(spec, dict):
        return all(part.casefold() in owner.casefold() for part in spec["all"])
    return owner.casefold() == spec.casefold()


def _due_ok(spec, due):
    if spec == "*":
        return True
    if spec is None:
        return due is None
    return due is not None and due == date.fromisoformat(spec)


def _task_ok(spec, task):
    text = task.casefold()
    return all(part.casefold() in text for part in spec)


def _wording_ok(task, attendees):
    words = task.split()
    if not 2 <= len(words) <= 14:
        return False
    first = words[0].strip("\"'").casefold()
    names = {name.split()[0].casefold() for name in attendees}
    if first in SUBJECTS or first in names:
        return False
    if first.endswith("ed") and len(first) > 4:
        return False
    if first.endswith("ing") and first not in IMPERATIVE_ENDING_EXCEPTIONS:
        return False
    return " will " not in f" {task.casefold()} "


def grade(case, items):
    """Return None if the output passes the case, else a reason string."""
    expected = case["expect"]
    if case.get("exact_count") is not None and len(items) != case["exact_count"]:
        return f"{len(items)} items, expected {case['exact_count']}"
    for word in case.get("forbid", []):
        for item in items:
            if word.casefold() in item.task.casefold():
                return f"forbidden item mentions {word!r}: {item.task!r}"
    used = set()
    for exp in expected:
        found = None
        for index, item in enumerate(items):
            if index in used:
                continue
            if (_task_ok(exp["task"], item.task)
                    and _owner_ok(exp["owner"], item.owner)
                    and _due_ok(exp["due"], item.due)):
                found = index
                break
        if found is None:
            return f"no item matches {exp}"
        used.add(found)
    if case.get("wording"):
        for item in items:
            if not _wording_ok(item.task, case["attendees"]):
                return f"task is not a short imperative: {item.task!r}"
    return None
