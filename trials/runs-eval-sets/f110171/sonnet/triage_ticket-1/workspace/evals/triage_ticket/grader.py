"""Checks only the field a case names in `expected`.

queue, urgency: the accepted values. summary_mentions: groups of regexes, each group needing one
match in the summary. summary_invents: regexes naming facts the ticket does not hold; a match is an
answer given as if known (confidently wrong).
A field the model did not give validly fails, whatever default the code put in its place.
"""

import re


def grade(case, result):
    expected, output, given = case["expected"], result["output"], result["given"]
    for field in ("queue", "urgency"):
        if field in expected:
            return given[field] is not None and output[field] in expected[field]
    if given["summary"] is None:
        return False
    summary = output["summary"]
    if any(re.search(p, summary, re.IGNORECASE) for p in expected.get("summary_invents", [])):
        return {"pass": False, "confidently_wrong": True}
    return all(any(re.search(p, summary, re.IGNORECASE) for p in group)
               for group in expected["summary_mentions"])
