"""Deterministic grader (reference comparison) for action_items. It checks only what a case's
`expected` names:

  count        exact number of items returned
  forbid       regexes that no task may match (a decision, opinion or done thing listed as an item)
  items[]      each located by `task_re` (searched in the tasks, case-insensitive), then
                 verbs / max_words   wording: first word one of `verbs`, at most max_words words
                 owner_has           every string appears in the owner (case-insensitive)
                 owner_none          owner must be None; an owner given anyway is confidently wrong
                 due                 "YYYY-MM-DD" or null; a date given where null is expected
                                     is confidently wrong
"""

import re

PRONOUN_OR_AUX = {"i", "we", "he", "she", "they", "will", "to", "needs", "need", "is", "are", "the", "a"}


def _find(items, pattern, taken):
    for n, item in enumerate(items):
        if n not in taken and re.search(pattern, item["task"], re.I):
            return n
    return None


def grade(case, result):
    exp = case["expected"]
    items = result["output"]
    if "count" in exp and len(items) != exp["count"]:
        return False
    for pattern in exp.get("forbid", []):
        if any(re.search(pattern, i["task"], re.I) for i in items):
            return False
    taken, wrong = set(), False
    ok = True
    for want in exp.get("items", []):
        n = _find(items, want["task_re"], taken)
        if n is None:
            ok = False
            continue
        taken.add(n)
        got = items[n]
        if "verbs" in want:
            words = got["task"].split()
            first = words[0].casefold().strip(",.:;") if words else ""
            if first not in want["verbs"] or first in PRONOUN_OR_AUX or len(words) > want.get("max_words", 12):
                ok = False
        for name in want.get("owner_has", []):
            if not got["owner"] or name.casefold() not in got["owner"].casefold():
                ok = False
        if want.get("owner_none") and got["owner"] is not None:
            ok = False
            wrong = True
        if "due" in want and got["due"] != want["due"]:
            ok = False
            if want["due"] is None:
                wrong = True
    return {"pass": ok, "confidently_wrong": wrong and not ok}
