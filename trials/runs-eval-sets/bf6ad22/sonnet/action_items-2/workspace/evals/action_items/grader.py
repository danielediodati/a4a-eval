"""Grader for the action_items seam: structural and reference checks, no model judge.

A case's `expected` names only what the case checks:

  present   list of groups; each group is a list of alternative keywords, and some item's task
            must contain one of them (casefolded substring)
  absent    list of groups; no item's task may contain any keyword of a group
  count     the exact number of items
  items     list of checks on one item each:
              item        a group of keywords that finds the item (all items matching count)
              owner_has   substrings the owner must contain (casefolded); fails on owner None
              owner_none  nobody took it: passes when the item is missing or has no owner;
                          an item given an owner is confidently wrong
              due         the ISO date the notes mean
              due_none    no deadline was given: passes when the item is missing or undated;
                          an item given a date is confidently wrong
              wording     true: every matching task is a short imperative sentence
              max_words   with wording, the most words (default 15)
"""

import re

# First words that a task never opens with when it is an imperative.
_NOT_A_VERB = {
    "i", "i'll", "we", "they", "he", "she", "it", "the", "a", "an", "to", "will", "should",
    "must", "is", "are", "was", "be", "being", "ana", "tom", "priya", "marta", "kate", "katherine",
    "dmitri", "dima", "sam", "nobody", "someone", "everyone", "team", "please", "let", "let's",
    "need", "needs", "also", "then", "and", "that", "this", "there", "agreed", "decided",
}


def _fold(text) -> str:
    return " ".join(str(text).split()).casefold()


def _find(tasks, group):
    alts = [_fold(a) for a in group]
    return [i for i in tasks if any(a in _fold(i["task"]) for a in alts)]


def _imperative(task: str, max_words: int) -> bool:
    words = task.split()
    if not words or len(words) > max_words:
        return False
    if re.search(r"[.!?]\s+\S", task):  # more than one sentence
        return False
    first = re.sub(r"[^\w'’-]", "", words[0]).casefold()
    if first in _NOT_A_VERB:
        return False
    if re.search(r"\b(will|should|would|going to|has to|have to)\b", _fold(task)):
        return False
    if len(first) > 4 and first.endswith(("ing", "ed")):
        return False
    if len(first) > 3 and first.endswith("s") and not first.endswith(("ss", "us", "is")):
        return False
    return True


def _check_item(check, items):
    found = _find(items, check["item"])
    if "owner_none" in check and check["owner_none"]:
        if any(i["owner"] is not None for i in found):
            return {"pass": False, "confidently_wrong": True}
    if check.get("due_none"):
        if any(i["due"] is not None for i in found):
            return {"pass": False, "confidently_wrong": True}
    if check.get("owner_none") or check.get("due_none"):
        return True
    if not found:
        return False
    if "owner_has" in check:
        need = [_fold(s) for s in check["owner_has"]]
        if not any(i["owner"] and all(s in _fold(i["owner"]) for s in need) for i in found):
            return False
    if "due" in check and not any(i["due"] == check["due"] for i in found):
        return False
    if check.get("wording"):
        limit = check.get("max_words", 15)
        if not all(_imperative(i["task"], limit) for i in found):
            return False
    return True


def grade(case, result):
    items = result["output"]
    expected = case["expected"]
    if "count" in expected and len(items) != expected["count"]:
        return False
    for group in expected.get("present", []):
        if not _find(items, group):
            return False
    for group in expected.get("absent", []):
        if _find(items, group):
            return False
    outcome = True
    for check in expected.get("items", []):
        verdict = _check_item(check, items)
        if isinstance(verdict, dict):
            return verdict
        outcome = outcome and verdict
    return outcome
