"""Grades one action_items output against what the case's `expected` names, and nothing else.

Deterministic: each check reads the seam's output (the items after the code has kept what it keeps).
"""

import re

# First words that cannot open an imperative task: pronouns, articles, modal verbs, group nouns, and
# the attendees' and other people's names.
NOT_IMPERATIVE = {
    "a", "an", "the", "we", "they", "he", "she", "it", "i", "there", "to", "will", "is", "are", "was",
    "were", "has", "have", "someone", "somebody", "nobody", "everyone", "team", "marta",
}
# Words ending in -ing or -ed that are imperatives all the same.
IMPERATIVE_WITH_ENDING = {"bring", "need", "embed", "proceed", "succeed", "exceed", "feed", "speed", "seed"}


def _imperative(task: str, names: set) -> bool:
    words = re.findall(r"[a-z']+", task.lower())
    if not words:
        return False
    first = words[0]
    if first in names or first in NOT_IMPERATIVE:
        return False
    if first in IMPERATIVE_WITH_ENDING:
        return True
    return not (first.endswith("ing") or first.endswith("ed"))


def grade(case: dict, result: dict) -> bool:
    expected = case.get("expected") or {}
    items = result["output"]["items"]

    if "count" in expected and len(items) != expected["count"]:
        return False
    if "min_items" in expected and len(items) < expected["min_items"]:
        return False
    if expected.get("wording"):
        names = {w for name in case["input"]["attendees"] for w in re.findall(r"[a-z']+", name.lower())}
        if not items or not all(_imperative(item["task"], names) for item in items):
            return False

    for want in expected.get("items", []):
        needle = want["has"].casefold()
        found = next((item for item in items if needle in item["task"].casefold()), None)
        if found is None:
            return False
        if "owner" in want and found["owner"] != want["owner"]:
            return False
        if "owner_has" in want:
            owner = (found["owner"] or "").casefold()
            if not found["owner"] or not all(name.casefold() in owner for name in want["owner_has"]):
                return False
        if "due" in want and found["due"] != want["due"]:
            return False
    return True
