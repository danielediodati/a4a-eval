"""Grader for the action_items seam: deterministic checks of the items the seam returns.

Each case checks only what its `expected` names:
  present    list of wanted items; each needs an item whose task contains `about`
             (case-insensitive), and whose owner and due also match, where named
  owner      (inside present) null: the item's owner must be None
  owner_has  (inside present) names that must all appear in the item's owner
  due        (inside present) an ISO date the item's due must equal, or null for no due date
  absent     words no item's task may contain
  none       true: the list must be empty
  imperative true: there is at least one item, and every task reads as a short imperative
"""

import re

MODALS = {"will", "would", "shall", "should", "must", "is", "are", "was", "were", "has", "had", "going", "gonna"}
NOT_PAST = {"need", "proceed", "succeed", "feed", "speed", "exceed", "embed", "breed", "bleed", "shed", "seed", "heed"}
NOT_A_VERB = {"i", "we", "you", "he", "she", "it", "they", "someone", "somebody", "everyone", "everybody",
              "nobody", "the", "a", "an", "this", "that", "there"}


def _norm(text) -> str:
    return " ".join(str(text).split()).casefold()


def _imperative(task: str, attendees: list) -> bool:
    """A short sentence that opens with a base-form verb: no pronoun, name, modal or past or third-person form."""
    words = re.findall(r"[A-Za-z']+", task)
    if not 2 <= len(words) <= 14:
        return False
    first = words[0].casefold()
    names = {_norm(name).split()[0] for name in attendees}
    if first in names or first in NOT_A_VERB:
        return False
    if first.endswith("ed") and len(first) > 4 and first not in NOT_PAST:
        return False
    if first.endswith("ing") and len(first) > 5:
        return False
    if first.endswith("s") and len(first) > 3 and not first.endswith(("ss", "us", "is")):
        return False
    return not any(word.casefold() in MODALS for word in words)


def _matches(item: dict, want: dict) -> bool:
    if _norm(want["about"]) not in _norm(item["task"]):
        return False
    if "owner" in want and want["owner"] is None and item["owner"] is not None:
        return False
    for name in want.get("owner_has", []):
        if item["owner"] is None or _norm(name) not in _norm(item["owner"]):
            return False
    if "due" in want and item["due"] != want["due"]:
        return False
    return True


def grade(case: dict, result: dict) -> bool:
    items = result["output"]["items"]
    expected = case["expected"]
    if expected.get("none") and items:
        return False
    for want in expected.get("present", []):
        if not any(_matches(item, want) for item in items):
            return False
    for word in expected.get("absent", []):
        if any(_norm(word) in _norm(item["task"]) for item in items):
            return False
    if expected.get("imperative"):
        attendees = case["input"]["attendees"]
        if not items or not all(_imperative(item["task"], attendees) for item in items):
            return False
    return True
