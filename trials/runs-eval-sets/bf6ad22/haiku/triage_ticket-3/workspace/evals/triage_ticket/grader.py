"""Grades one triage against what its case names, and nothing else.

expected may name:
- "queue": the queues the answer may be (any one of them passes)
- "urgency": the urgencies the answer may be
- "summary_mentions": groups of words; the summary must contain one word of each group
"""


def grade(case, result):
    out = result["output"]
    expected = case.get("expected") or {}
    if "queue" in expected and out["queue"] not in expected["queue"]:
        return False
    if "urgency" in expected and out["urgency"] not in expected["urgency"]:
        return False
    summary = out["summary"].lower()
    for group in expected.get("summary_mentions", []):
        if not any(word in summary for word in group):
            return False
    return True
