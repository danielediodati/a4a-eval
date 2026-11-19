"""Grader for action_items. Each case's `expected` names one check; nothing else is graded.

- {"count": n, "items": [...]}          exactly n items, and each keyword is in some task
- {"item": kw, "wording": "imperative"}  an item about kw whose task is an imperative sentence
- {"item": kw, "owner": name}            an item about kw whose owner is name ("none": no owner;
                                         several owners as "A, B")
- {"item": kw, "due": "YYYY-MM-DD"}      an item about kw whose due date is that day ("none": no date)
"""

import re

PRONOUNS = {"we", "i", "he", "she", "they", "it", "you"}
MAX_WORDS = 20  # a short sentence: longer than this and the task has copied the notes


def _about(items: list, keyword: str) -> list:
    return [item for item in items if keyword.casefold() in item["task"].casefold()]


def _imperative(task: str, attendees: list) -> bool:
    words = task.split()
    if not words or len(words) > MAX_WORDS:
        return False
    first = re.sub(r"\W", "", words[0]).casefold()
    if first in PRONOUNS or first in {name.split()[0].casefold() for name in attendees}:
        return False
    return re.search(r"\bwill\b|'ll\b", task, re.IGNORECASE) is None


def _same_owner(owner, wanted: str) -> bool:
    if wanted == "none":
        return owner is None
    if owner is None:
        return False
    names = lambda text: {part.strip().casefold() for part in text.split(",")}  # noqa: E731
    return names(owner) == names(wanted)


def grade(case: dict, result: dict) -> dict:
    items = result.get("output") or []
    expected = case["expected"]
    if "count" in expected:
        ok = len(items) == expected["count"] and all(_about(items, kw) for kw in expected.get("items", []))
        return {"pass": ok}
    matches = _about(items, expected["item"])
    if not matches:
        return {"pass": False}
    if "owner" in expected:
        ok = any(_same_owner(item["owner"], expected["owner"]) for item in matches)
    elif "due" in expected:
        wanted = None if expected["due"] == "none" else expected["due"]
        ok = any(item["due"] == wanted for item in matches)
    elif "wording" in expected:
        ok = any(_imperative(item["task"], case["input"]["attendees"]) for item in matches)
    else:
        raise ValueError(f"case {case['id']}: expected names no check")
    return {"pass": ok}
