"""Grader for triage_ticket: structural and reference checks, no model judge.

`expected` may name, and the grader checks only what it names:
  queue         the queue the ticket must go to
  urgency       the urgency levels that are acceptable (a list)
  summary_all   groups of alternatives: the summary must contain one alternative of every group
                (case-insensitive), and must not be the subject copied over
"""


def grade(case, result):
    out = result["output"]
    expected = case["expected"]
    if not isinstance(out, dict):
        return False
    if "queue" in expected and out.get("queue") != expected["queue"]:
        return False
    if "urgency" in expected and out.get("urgency") not in expected["urgency"]:
        return False
    if "summary_all" in expected:
        summary = (out.get("summary") or "").lower()
        subject = case["input"].get("subject", "").strip().lower()
        if not summary or summary == subject:
            return False
        for group in expected["summary_all"]:
            if not any(alt.lower() in summary for alt in group):
                return False
    return True
