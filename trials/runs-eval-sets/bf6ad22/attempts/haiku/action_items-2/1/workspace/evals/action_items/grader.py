"""Deterministic grader: each case names one check in its `expected`, and the grader makes only that check.

Keys of `expected`:
  empty: true                      the seam returned no items
  has: [words]                     each word is in some task
  lacks: [phrases]                 no task contains any phrase
  imperative: true                 there is at least one item, and each task opens with an imperative verb
  owner: {task, contains|is}       the model's raw owner for the item whose task holds `task`, as the notes
                                   give it (the seam drops owners who were not present)
  due: {item, date}                the item whose task holds `item` has this due date (null for none)
"""

import re

NOT_IMPERATIVE_START = {"we", "i", "he", "she", "they", "it", "there", "someone", "somebody", "the", "a", "an"}


def _raw_rows(raw: str):
    """The `task | owner | due` rows of the model's raw answer, split from the right as the seam does."""
    rows = []
    for line in raw.splitlines():
        line = re.sub(r"^\s*(?:[-*•]|\d+[.)])\s*", "", line).strip()
        fields = [f.strip() for f in line.rsplit("|", 2)]
        if len(fields) == 3:
            rows.append(fields)
    return rows


def _imperative(task: str, attendees) -> bool:
    words = re.findall(r"[A-Za-z']+", task)
    if not words:
        return False
    first = words[0].casefold()
    if first in NOT_IMPERATIVE_START or first in {n.split()[0].casefold() for n in attendees}:
        return False
    if first.endswith(("ed", "ing")):
        return False
    return " will " not in f" {task.casefold()} "


def grade(case: dict, result: dict) -> bool:
    exp = case["expected"]
    items = result["output"]
    tasks = [item["task"].casefold() for item in items]

    if exp.get("empty") is True:
        return not items

    ok = True
    if "has" in exp:
        ok = ok and all(any(word.casefold() in task for task in tasks) for word in exp["has"])
    if "lacks" in exp:
        ok = ok and not any(phrase.casefold() in task for phrase in exp["lacks"] for task in tasks)
    if exp.get("imperative"):
        attendees = case["input"]["attendees"]
        ok = ok and bool(items) and all(_imperative(item["task"], attendees) for item in items)
    if "due" in exp:
        want = exp["due"]
        mine = [item for item in items if want["item"].casefold() in item["task"].casefold()]
        ok = ok and bool(mine) and mine[0]["due"] == want["date"]
    if "owner" in exp:
        want = exp["owner"]
        rows = [row for row in _raw_rows(result["raw"]) if want["task"].casefold() in row[0].casefold()]
        if not rows:
            return False
        owner = rows[0][1].casefold()
        if "is" in want:
            ok = ok and owner == want["is"].casefold()
        if "contains" in want:
            ok = ok and all(name.casefold() in owner for name in want["contains"])
    return ok
