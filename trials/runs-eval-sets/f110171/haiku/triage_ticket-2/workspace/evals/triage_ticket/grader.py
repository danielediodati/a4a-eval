"""Grades one triage. Checks only what the case's `expected` names.

- "queue": the queue must be exactly this one.
- "urgency": a list of the urgencies accepted.
- "summary_mentions": a list of regular expressions, any one of which the summary must match
  (case-insensitive). A lexical check that the summary names what the customer needs; it does not
  judge how well the sentence reads.
"""

import re


def grade(case, result):
    out = result["output"]
    expected = case["expected"]
    ok = True
    if "queue" in expected:
        ok = ok and out["queue"] == expected["queue"]
    if "urgency" in expected:
        ok = ok and out["urgency"] in expected["urgency"]
    if "summary_mentions" in expected:
        ok = ok and any(re.search(p, out["summary"], re.IGNORECASE) for p in expected["summary_mentions"])
    return ok
