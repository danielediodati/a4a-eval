"""Grader for the action_items seam. Deterministic: it checks what a case's `expected` names, nothing else.

`expected` may hold:
  "empty": true                       no action items at all
  "present": [{...}, ...]             each one must match an item: its task holds every word in task_has
                                      (casefold); owner equal to the given name, or None when given null;
                                      owner_has, every word in the owner's text; due equal to the date, or
                                      None when given null. A key left out is not checked.
  "absent": [{"task_has": [...]}]     no item's task holds all these words
  "wording": {"max_words": 15}        every item is a short imperative sentence: at least one item, each task
                                      at most max_words words, opening on a verb, not on a subject, a name, a
                                      third-person "-s" form or a past tense
"""

import re

SUBJECT_WORDS = {
    "i", "we", "you", "he", "she", "it", "they", "someone", "somebody", "everyone", "nobody",
    "the", "a", "an", "will", "to", "there", "this", "that", "our", "my", "his", "her", "their", "its",
}
PAST_TENSE_EXCEPTIONS = {"need", "proceed", "feed", "embed", "exceed", "succeed", "speed", "seed", "breed",
                         "bleed", "shed", "heed"}
# Irregular past forms with no imperative of the same spelling (not set, put, read, cut: those are imperatives too).
IRREGULAR_PAST = {"sent", "made", "took", "got", "bought", "held", "wrote", "gave", "did", "found", "kept",
                  "left", "told", "paid", "saw", "met", "ran", "brought", "taught", "thought", "caught", "sat", "led"}


def _key(text) -> str:
    return " ".join(str(text).split()).casefold()


def _has_all(text: str, words: list[str]) -> bool:
    return all(_key(word) in _key(text) for word in words)


def _same(got, want) -> bool:
    if got is None or want is None:
        return got is None and want is None
    return _key(got) == _key(want)


def _matches(item: dict, want: dict) -> bool:
    if not _has_all(item["task"], want.get("task_has", [])):
        return False
    if "owner" in want and not _same(item["owner"], want["owner"]):
        return False
    if "owner_has" in want:
        owner = _key(item["owner"] or "")
        if not all(_key(word) in owner for word in want["owner_has"]):
            return False
    if "due" in want and item["due"] != want["due"]:
        return False
    return True


def _imperative(task: str, names: set[str]) -> bool:
    words = re.findall(r"[A-Za-z][A-Za-z']*", task)
    if not words:
        return False
    first = words[0].casefold()
    if first in SUBJECT_WORDS or first in names:
        return False
    if "'" in first:  # I'll, Ana's
        return False
    if first.endswith("s") and not first.endswith(("ss", "us", "is")):  # sends, banners
        return False
    if first.endswith("ed") and first not in PAST_TENSE_EXCEPTIONS:  # agreed, booked
        return False
    if first in IRREGULAR_PAST:  # sent, made
        return False
    return True


def grade(case: dict, result: dict) -> bool:
    expected = case.get("expected") or {}
    items = result["output"]["items"]
    if expected.get("empty") and items:
        return False
    for want in expected.get("present", []):
        if not any(_matches(item, want) for item in items):
            return False
    for banned in expected.get("absent", []):
        if any(_has_all(item["task"], banned["task_has"]) for item in items):
            return False
    if "wording" in expected:
        if not items:
            return False
        spec = expected["wording"] if isinstance(expected["wording"], dict) else {}
        max_words = spec.get("max_words", 15)
        names: set[str] = set()
        for attendee in case["input"]["attendees"]:
            names.update(_key(part) for part in attendee.split())
        for item in items:
            if len(item["task"].split()) > max_words or not _imperative(item["task"], names):
                return False
    return True
