"""Checks only what the case's `expected` names.

queue, urgency: the accepted values.
summary_has: groups of regexes; the summary matches at least one regex of every group.
summary_invents: regexes for facts the ticket does not hold; matching one is confidently wrong.
"""

import re


def grade(case, result):
    expected, output = case["expected"], result["output"]
    for field in ("queue", "urgency"):
        if field in expected and output[field] not in expected[field]:
            return False
    summary = (output["summary"] or "").casefold()
    if any(re.search(p, summary) for p in expected.get("summary_invents", [])):
        return {"pass": False, "confidently_wrong": True}
    if "summary_invents" in expected and not summary:
        return False
    return all(any(re.search(p, summary) for p in group) for group in expected.get("summary_has", []))
