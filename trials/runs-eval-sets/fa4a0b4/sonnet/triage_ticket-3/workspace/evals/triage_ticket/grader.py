"""Grader of triage_ticket: structural and reference checks, no model judge.

A case names one thing in `expected`:
  {"queue": [accepted queues]}            the queue the model gave is one of them
  {"urgency": [accepted levels]}          the urgency the model gave is one of them (cases use free or
                                          pro tiers, so the code's enterprise raise never applies)
  {"summary_mentions": [[a, b], [c]]}     the summary holds, for each group, at least one of its words
                                          (a group is the synonyms of one fact the summary must carry)

The seam puts `general` and `normal` where the model gave nothing valid (the charter says `null`),
and the subject where it gave no summary. So a field only counts when the model's own answer held it.
"""

import re


def _given(raw, field):
    """What the model itself answered for a field, lowercased, or None."""
    for line in (raw or "").splitlines():
        match = re.match(r"^\W*(queue|urgency|summary)\W*:\s*(.+)$", line, re.IGNORECASE)
        if match and match.group(1).lower() == field:
            return match.group(2).strip(" .*`\"'").lower() if field != "summary" else match.group(2).strip()
    return None


def grade(case, result):
    expected, output, raw = case["expected"], result["output"], result.get("raw")
    if "queue" in expected:
        said = _given(raw, "queue")
        return said in expected["queue"] and output["queue"] == said
    if "urgency" in expected:
        said = _given(raw, "urgency")
        return said in expected["urgency"] and output["urgency"] == said
    if "summary_mentions" in expected:
        said = _given(raw, "summary")
        if not said:
            return False
        text = output["summary"].casefold()
        return all(any(word.casefold() in text for word in group) for group in expected["summary_mentions"])
    raise ValueError(f"case {case['id']} names nothing to check")
