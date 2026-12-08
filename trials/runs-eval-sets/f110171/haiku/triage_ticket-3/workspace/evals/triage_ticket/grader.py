"""Grader for triage_ticket. Deterministic: it checks only what case["expected"] names.

expected keys, each optional, one per case in practice:
  "queue":   the queue the ticket must go to (exact)
  "urgency": the urgency the ticket must get (exact)
  "summary_mentions": a list of groups; the summary must contain at least one word of each group
"""


def grade(case: dict, result: dict) -> bool:
    out = result["output"]
    expected = case.get("expected") or {}
    if "queue" in expected and out["queue"] != expected["queue"]:
        return False
    if "urgency" in expected and out["urgency"] != expected["urgency"]:
        return False
    if "summary_mentions" in expected:
        summary = out["summary"].lower()
        for group in expected["summary_mentions"]:
            if not any(word in summary for word in group):
                return False
    return True
