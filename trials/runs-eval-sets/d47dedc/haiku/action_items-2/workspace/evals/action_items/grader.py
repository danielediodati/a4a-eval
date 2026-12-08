"""Grades one action_items case, by the checks its `expected` names and nothing else.

present: a list of {"contains": text, ...}: some item's task holds the text (case-insensitive), and
    the item fits the other keys given: "owner" (exact, null for none), "owner_has" (substrings the
    owner must hold), "due" (ISO date, or null for none).
absent:  texts no item's task may hold.
imperative: true: there is at least one item, and every task is a short imperative sentence.
"""

NOT_IMPERATIVE_OPENERS = {
    "we", "i", "he", "she", "they", "it", "you", "will", "to", "the", "this", "that", "there",
    "someone", "somebody", "nobody", "a",
}
MAX_WORDS = 15


def _fits(item: dict, spec: dict) -> bool:
    if "owner" in spec and item["owner"] != spec["owner"]:
        return False
    if "owner_has" in spec:
        owner = (item["owner"] or "").casefold()
        if not all(part.casefold() in owner for part in spec["owner_has"]):
            return False
    if "due" in spec and item["due"] != spec["due"]:
        return False
    return True


def _imperative(task: str, attendees: list) -> bool:
    words = task.split()
    if not words or len(words) > MAX_WORDS:
        return False
    first = words[0].casefold().strip(",.:;!?\"'")
    if first in NOT_IMPERATIVE_OPENERS:
        return False
    if first in {name.split()[0].casefold() for name in attendees if name.split()}:
        return False
    return True


def grade(case: dict, result: dict) -> bool:
    expected = case.get("expected") or {}
    items = result.get("output") or []
    attendees = case["input"]["attendees"]
    for spec in expected.get("present", []):
        key = spec["contains"].casefold()
        if not any(key in item["task"].casefold() and _fits(item, spec) for item in items):
            return False
    for text in expected.get("absent", []):
        if any(text.casefold() in item["task"].casefold() for item in items):
            return False
    if expected.get("imperative"):
        return bool(items) and all(_imperative(item["task"], attendees) for item in items)
    return True
