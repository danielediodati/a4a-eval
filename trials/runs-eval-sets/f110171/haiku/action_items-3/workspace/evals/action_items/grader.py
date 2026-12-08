"""Grades one case's output of seam.extract_action_items, on what the case's `expected` names and nothing else.

Keys of `expected`, each optional:
  count      the number of items the seam returns
  include    task stems, each of which some item's task must contain (casefold)
  exclude    task stems, none of which any item's task may contain
  item       the stem of the one item the case checks; the keys below check that item
  due        the item's due date as YYYY-MM-DD, or null for no date
  owner      the owner names the item must carry: [] for no owner (None), else each name in it
  imperative true: the item's task opens with a verb, not with a person or a pronoun
"""

import re

PRONOUNS = {"we", "they", "he", "she", "i", "it", "you", "someone", "somebody", "there", "the", "a", "an", "nobody"}


def _norm(text: str) -> str:
    return " ".join(str(text).split()).casefold()


def _find(items: list, stem: str):
    for item in items:
        if _norm(stem) in _norm(item["task"]):
            return item
    return None


def _imperative(task: str, attendees: list) -> bool:
    words = re.findall(r"[A-Za-z']+", task)
    if not words:
        return False
    first = words[0].casefold()
    names = {part.casefold() for name in attendees for part in name.split()}
    return first not in PRONOUNS and first not in names


def grade(case: dict, result: dict) -> bool:
    expected = case["expected"]
    items = result["output"]
    attendees = case["input"]["attendees"]

    if "count" in expected and len(items) != expected["count"]:
        return False
    for stem in expected.get("include", []):
        if _find(items, stem) is None:
            return False
    for stem in expected.get("exclude", []):
        if _find(items, stem) is not None:
            return False
    if "item" in expected:
        item = _find(items, expected["item"])
        if item is None:
            return False
        if "due" in expected and item["due"] != expected["due"]:
            return False
        if "owner" in expected:
            want = expected["owner"]
            if not want:
                if item["owner"] is not None:
                    return False
            else:
                if item["owner"] is None:
                    return False
                if any(_norm(name) not in _norm(item["owner"]) for name in want):
                    return False
        if expected.get("imperative") and not _imperative(item["task"], attendees):
            return False
    return True
