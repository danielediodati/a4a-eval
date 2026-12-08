"""Grades the one field a case names in `expected`; the rest of the output is left alone.

A field passes only if the model itself gave it: the code's fallback (`general`, `normal`, the
subject) is not a decision of the model, and the charter says an invalid field is not a default.

queue, urgency: the allowed values.
summary: groups of regex terms, at least one term of each group present; `invents` lists what a
summary of a vague ticket cannot know, and saying it is a confident wrong answer.
"""

import re

import seam  # on the path through system.py


def _found(term, text):
    return re.search(r"\b(?:" + term + ")", text, re.IGNORECASE) is not None


def grade(case, result):
    expected = case["expected"]
    given = seam._parse_fields(result["answer"])
    output = result["output"]

    for field, allowed in (("queue", seam.QUEUES), ("urgency", seam.URGENCIES)):
        if field in expected:
            if seam._choice(given.get(field), allowed, None) is None:
                return False
            return output[field] in expected[field]

    if not given.get("summary"):
        return False
    summary = output["summary"]
    if any(_found(term, summary) for term in expected.get("invents", [])):
        return {"pass": False, "confidently_wrong": True}
    return all(any(_found(term, summary) for term in group) for group in expected["summary"])
