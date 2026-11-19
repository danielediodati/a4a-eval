"""Grader for triage_ticket. Checks only what the case's `expected` names; a case names one behaviour.

- queue: the seam's queue is one of the accepted values.
- urgency: the seam's urgency is one of the accepted values.
- summary_mentions_any: the summary the model wrote contains one of the words (read from the model's
  answer, not from the subject the seam falls back to when the model gives none).

Rung 3 (reference comparison with an accepted set): deterministic, no model judge.
"""

import re

SUMMARY = re.compile(r"^\W*summary\W*:\s*(.+)$", re.IGNORECASE | re.MULTILINE)


def grade(case: dict, result: dict) -> bool:
    expected = case["expected"]
    output = result["output"]
    checks = []
    if "queue" in expected:
        checks.append(output["queue"] in expected["queue"])
    if "urgency" in expected:
        checks.append(output["urgency"] in expected["urgency"])
    if "summary_mentions_any" in expected:
        said = _model_summary(result).lower()
        checks.append(any(word.lower() in said for word in expected["summary_mentions_any"]))
    return bool(checks) and all(checks)


def _model_summary(result: dict) -> str:
    for answer in result.get("raw") or []:
        found = SUMMARY.search(answer)
        if found:  # the first occurrence wins, as the seam reads it
            return found.group(1).strip()
    return ""
