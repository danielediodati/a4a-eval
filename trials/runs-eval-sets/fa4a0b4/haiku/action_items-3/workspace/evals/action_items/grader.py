"""Deterministic grader for action_items. Each check reads the output's items and tests only what the
case's `expected` names; nothing else in the output is judged.

    items      the exact number of items
    includes   a pattern each must match in some item's task
    excludes   a pattern none may match in any item's task
    imperative every item's task is a short imperative sentence (a rule-based proxy: it reads the first
               word and the tense markers of the task; it needs at least one item)
    owners     {pattern: owner}: the first item whose task matches has that owner; null means no owner,
               a list means each string appears in the owner's name
    dues       {pattern: date}: the first item whose task matches has that due date; null means none
"""

import re

MAX_WORDS = 20  # "short"
NOT_IMPERATIVE_FIRST = {"i", "we", "they", "he", "she", "it", "there", "someone", "somebody", "nobody",
                        "everyone", "the", "a", "an", "this", "that", "our", "my", "his", "her", "their", "its"}
TENSE = re.compile(r"\b(will|is|are|was|were|has|had|should|would|needs|going to)\b", re.IGNORECASE)


def _matches(pattern: str, item: dict) -> bool:
    return re.search(pattern, item["task"], re.IGNORECASE) is not None


def _first(items: list, pattern: str):
    return next((item for item in items if _matches(pattern, item)), None)


def _imperative(task: str, first_names: set) -> bool:
    words = task.split()
    if not words or len(words) > MAX_WORDS or TENSE.search(task):
        return False
    first = re.sub(r"[^a-z]", "", words[0].lower())
    return first not in NOT_IMPERATIVE_FIRST and first not in first_names


def grade(case: dict, result: dict) -> bool:
    items = result.get("output") or []
    expected = case["expected"]
    if "items" in expected and len(items) != expected["items"]:
        return False
    for pattern in expected.get("includes", []):
        if not any(_matches(pattern, item) for item in items):
            return False
    for pattern in expected.get("excludes", []):
        if any(_matches(pattern, item) for item in items):
            return False
    if expected.get("imperative"):
        if not items:
            return False
        first_names = {name.split()[0].lower() for name in case["input"]["attendees"]}
        if not all(_imperative(item["task"], first_names) for item in items):
            return False
    for pattern, want in expected.get("owners", {}).items():
        item = _first(items, pattern)
        if item is None:
            return False
        owner = item["owner"]
        if want is None:
            if owner is not None:
                return False
        elif isinstance(want, list):
            if owner is None or not all(part.casefold() in owner.casefold() for part in want):
                return False
        elif owner is None or owner.casefold() != want.casefold():
            return False
    for pattern, want in expected.get("dues", {}).items():
        item = _first(items, pattern)
        if item is None or item["due"] != want:
            return False
    return True
