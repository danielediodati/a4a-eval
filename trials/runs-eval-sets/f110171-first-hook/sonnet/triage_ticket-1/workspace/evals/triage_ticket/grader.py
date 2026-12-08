"""Reference grader: checks only what the case's `expected` names.

queue, urgency   the accepted values
mentions         groups of regexes; the summary must match at least one of each group
invents          regexes for facts the ticket does not give; a summary matching one is
                 confidently wrong
"""

import re


def grade(case, result):
    expected, output = case["expected"], result["output"]
    for field in ("queue", "urgency"):
        if field in expected and output[field] not in expected[field]:
            return False
    summary = output["summary"].lower()
    if any(re.search(pattern, summary) for pattern in expected.get("invents", [])):
        return {"pass": False, "confidently_wrong": True}
    return all(any(re.search(pattern, summary) for pattern in group)
               for group in expected.get("mentions", []))
