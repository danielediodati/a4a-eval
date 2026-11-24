"""Deterministic grader (reference comparison on the structured items the seam returns).

A case's `expected` names only what it checks:

  include   [{"kw": [..], "owner": [..] | null, "due": "YYYY-MM-DD" | null}, ...]
            each entry needs an item whose task contains one of `kw` (lowercase substrings); where the
            entry names `owner` (every token must be in the owner, or null: no owner) or `due` (the
            date, or null: none) the item must match it too.
  exclude   [[kw, ..], ...]  no item's task contains any of these words (a decision, an opinion, a
            thing already done must not be listed).
  max_items the most items the notes hold.
  wording   true: there is at least one item and every task is a short imperative sentence.

A null owner or due that the seam fills in is an answer given as if it knew: confidently wrong.
"""

NOT_IMPERATIVE_START = {
    "will", "to", "we", "he", "she", "they", "i", "it", "the", "a", "an", "is", "are", "was", "were",
    "should", "needs", "need", "must", "has", "have", "had", "also", "then", "and", "that",
}
ED_ING_OK = {"need", "proceed", "feed", "embed", "speed", "succeed", "exceed", "reed", "bleed"}
MAX_WORDS = 12


def _lower(text) -> str:
    return " ".join(str(text or "").split()).casefold()


def _imperative(task: str, attendees: list) -> bool:
    words = task.split()
    if not words or len(words) > MAX_WORDS:
        return False
    first = _lower(words[0]).strip(",.:;")
    names = {part for name in attendees for part in _lower(name).split()}
    if first in NOT_IMPERATIVE_START or first in names:
        return False
    if (first.endswith("ing") or first.endswith("ed")) and first not in ED_ING_OK:
        return False
    low = _lower(task)
    if " will " in f" {low} " or "'ll " in low or " is going to " in low:
        return False
    return True


def grade(case, result):
    expected = case["expected"]
    items = result["output"]
    tasks = [_lower(i["task"]) for i in items]
    wrong = False

    if "max_items" in expected and len(items) > expected["max_items"]:
        return False
    for words in expected.get("exclude", []):
        if any(w.casefold() in t for t in tasks for w in words):
            return False
    if expected.get("wording"):
        if not items:
            return False
        if not all(_imperative(i["task"], case["input"]["attendees"]) for i in items):
            return False

    for entry in expected.get("include", []):
        found = [i for i, t in zip(items, tasks) if any(w.casefold() in t for w in entry["kw"])]
        if not found:
            return False
        ok, wrong = False, False
        for item in found:
            good = True
            if "owner" in entry:
                owner = _lower(item["owner"])
                if entry["owner"] is None:
                    if owner:
                        wrong = True
                        good = False
                elif not owner or not all(tok.casefold() in owner for tok in entry["owner"]):
                    good = False
            if "due" in entry:
                if entry["due"] is None:
                    if item["due"]:
                        wrong = True
                        good = False
                elif item["due"] != entry["due"]:
                    good = False
            if good:
                ok = True
                break
        if not ok:
            return {"pass": False, "confidently_wrong": wrong}
    return True
