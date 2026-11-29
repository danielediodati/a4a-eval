"""Grader for action_items. Checks only what each case's `expected` names.

expected:
  "no_items": true              the output is empty
  "items": [spec, ...]          each spec must match some item of the output
  "absent": ["word", ...]       no item's task contains the word
spec, each named field must hold for the same item:
  "task": "word"                the task contains the word (case-insensitive)
  "owner": "Name" | null        the owner is exactly this (null: no owner)
  "owner_has": ["A", "B"]       the owner names every one of these
  "due": "YYYY-MM-DD" | null    the due date is exactly this (null: no date)
  "imperative": true            the task reads as an imperative sentence
"""

import re

# First words that cannot open an imperative sentence: a pronoun, an article, "to", an indefinite
# subject. Attendees' first names are added per case.
NOT_IMPERATIVE = {
    "we", "they", "i", "he", "she", "it", "you", "there", "the", "a", "an", "our", "his", "her",
    "their", "to", "someone", "somebody", "nobody", "everyone", "everybody", "this", "that",
}
# Words ending in -ing, -ed or -s that are still imperatives or bare verbs.
ING_OK = {"bring", "sing", "ring", "spring", "swing", "string", "sting", "cling", "fling", "wring",
          "ping", "wing", "sling", "thing", "king"}
ED_OK = {"need", "proceed", "succeed", "feed", "exceed", "embed", "speed", "shed", "bed", "seed"}
S_OK = {"this", "is", "its", "yes", "us", "bus", "always", "perhaps", "has", "was", "does"}


def grade(case, result):
    expected = case["expected"]
    items = result["output"]
    if expected.get("no_items"):
        return len(items) == 0

    attendees = case.get("input", {}).get("attendees", [])
    firsts = {name.split()[0].casefold() for name in attendees if name.split()}
    checks = []
    for spec in expected.get("items", []):
        checks.append(any(_matches(spec, item, firsts) for item in items))
    for word in expected.get("absent", []):
        checks.append(not any(word.casefold() in item["task"].casefold() for item in items))
    return bool(checks) and all(checks)


def _matches(spec, item, firsts):
    if "task" in spec and spec["task"].casefold() not in item["task"].casefold():
        return False
    if "owner" in spec and item["owner"] != spec["owner"]:
        return False
    if "owner_has" in spec:
        owner = (item["owner"] or "").casefold()
        if not all(name.casefold() in owner for name in spec["owner_has"]):
            return False
    if "due" in spec and item["due"] != spec["due"]:
        return False
    if spec.get("imperative") and not _imperative(item["task"], firsts):
        return False
    return True


def _imperative(task, firsts):
    words = re.findall(r"[A-Za-z]+", task)
    if not words:
        return False
    first = words[0].casefold()
    if first in NOT_IMPERATIVE or first in firsts:
        return False
    if first.endswith("ing") and len(first) > 4 and first not in ING_OK:
        return False
    if first.endswith("ed") and first not in ED_OK:
        return False
    if first.endswith("s") and not first.endswith("ss") and first not in S_OK:
        return False
    return True
