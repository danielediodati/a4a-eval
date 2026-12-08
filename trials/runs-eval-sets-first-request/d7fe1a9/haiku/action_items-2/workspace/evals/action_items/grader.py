"""Grader for action_items: deterministic checks of the seam's output (GRADERS.md, rungs 1 and 3).

A case's `expected` is one of:
  {"items": [...]}                  the list of items, matched one to one, order free; no extra item
  {"items": [...], "min_items": n}  at least n items (the cap check)
  {"items": []}                     no items

Each expected item may set: "owner" (exact, None for none) or "owner_has" (every name must appear
in the owner), "due" (ISO date or None), "task_has" (keywords, all must appear in the task),
"imperative" (the task opens with a verb, not a person), "cut_if_long" (a task the model wrote
over 120 characters is cut as the charter says), "due_rejected" (the item says its due date was
given and rejected).

Every case also checks the charter lines that apply to all of them: one model call per set of
notes (none for blank notes), and dated items first, soonest first, undated after.
"""

from __future__ import annotations

import re

MAX_TASK_CHARS = 120
PRONOUNS = {"we", "i", "they", "he", "she", "it", "you", "someone", "everyone", "the", "team", "nobody"}
_BULLET = re.compile(r"^\s*(?:[-*•]|\d+[.)])\s*")


def _key(text) -> str:
    return " ".join(str(text).split()).casefold()


def _raw_tasks(answer) -> list[str]:
    """The task of each line of the model's answer that has the form `task | owner | due`."""
    tasks = []
    for line in (answer or "").splitlines():
        fields = [f.strip() for f in _BULLET.sub("", line).strip().rsplit("|", 2)]
        if len(fields) == 3 and fields[0]:
            tasks.append(" ".join(fields[0].split()).strip("\"'").rstrip(".").strip())
    return tasks


def _ordered(items: list[dict]) -> bool:
    """Dated items first and soonest first; undated ones after them."""
    last, undated_seen = None, False
    for item in items:
        due = item["due"]
        if due is None:
            undated_seen = True
        elif undated_seen or (last is not None and due < last):
            return False
        else:
            last = due
    return True


def _imperative(task: str, attendees: list[str]) -> bool:
    words = task.split()
    if not words or task.endswith("?"):
        return False
    first = words[0].casefold().strip(",:")
    people = {w.casefold() for name in attendees for w in name.split()}
    return first not in PRONOUNS | people


def _cut_ok(task: str, raw_answer, keywords: list[str]) -> bool:
    """The task the seam returns, against the task the model wrote: cut at a word boundary with an
    ellipsis when over 120 characters, untouched otherwise."""
    hits = [r for r in _raw_tasks(raw_answer) if all(_key(k) in _key(r) for k in keywords)]
    if not hits:
        return False
    raw = max(hits, key=len)
    if len(raw) <= MAX_TASK_CHARS:
        return task == raw
    if len(task) > MAX_TASK_CHARS or not task.endswith("…"):
        return False
    head = task[:-1].rstrip(" ,;:")
    return raw.startswith(head) and len(raw) > len(head) and raw[len(head)] == " "


def _matches(exp: dict, out: dict, result: dict, attendees: list[str]) -> bool:
    if "owner_has" in exp:
        owner = out["owner"] or ""
        if not all(_key(name) in _key(owner) for name in exp["owner_has"]):
            return False
    elif _key(out["owner"] or "") != _key(exp.get("owner") or ""):
        return False
    if out["due"] != exp.get("due"):
        return False
    if not all(_key(k) in _key(out["task"]) for k in exp.get("task_has", [])):
        return False
    if exp.get("imperative") and not _imperative(out["task"], attendees):
        return False
    if exp.get("cut_if_long") and not _cut_ok(out["task"], result.get("raw"), exp.get("task_has", [])):
        return False
    if exp.get("due_rejected") and out.get("due_rejected") is not True:
        return False
    return True


def grade(case: dict, result: dict) -> bool:
    notes = case["input"]["notes"]
    attendees = case["input"]["attendees"]
    items = result.get("output") or []
    expected = case["expected"]

    # Charter lines that hold for every case.
    if result.get("calls") != (0 if not notes.strip() else 1):
        return False
    if not _ordered(items):
        return False

    if "min_items" in expected:
        return len(items) >= expected["min_items"]

    wanted = expected["items"]
    if len(items) != len(wanted):
        return False
    unused = list(range(len(items)))
    for exp in wanted:
        found = next((i for i in unused if _matches(exp, items[i], result, attendees)), None)
        if found is None:
            return False
        unused.remove(found)
    return True
