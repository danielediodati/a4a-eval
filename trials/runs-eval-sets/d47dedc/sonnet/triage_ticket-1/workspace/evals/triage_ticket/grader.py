"""Deterministic grader (rungs 1 and 3): checks only what a case's `expected` names.

expected = {"queue": [accepted queues]}              the queue is one of them
expected = {"urgency": [accepted levels]}            the urgency is one of them (cases use free/pro tiers,
                                                     so the enterprise raise does not move it)
expected = {"summary_mentions": [[alts], [alts]]}    for each group, the summary contains one of the
                                                     alternatives (case-insensitive)
"""


def grade(case, result):
    out, exp = result["output"], case["expected"]
    if "queue" in exp and out["queue"] not in exp["queue"]:
        return False
    if "urgency" in exp and out["urgency"] not in exp["urgency"]:
        return False
    if "summary_mentions" in exp:
        summary = (out["summary"] or "").lower()
        if not summary or "\n" in summary:
            return False
        for alternatives in exp["summary_mentions"]:
            if not any(a.lower() in summary for a in alternatives):
                return False
    return True
