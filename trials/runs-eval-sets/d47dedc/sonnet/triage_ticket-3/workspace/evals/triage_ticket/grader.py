"""Deterministic grader (rungs 1 and 3): checks only what a case's `expected` names.

expected = {"queue_in": [...]}              the queue is one of these
           {"urgency_in": [...]}            the urgency is one of these
           {"summary_mentions": [[a, b], [c]]}  every group has at least one of its words in the summary
"""


def grade(case, result):
    out, expected = result["output"], case["expected"]
    if "queue_in" in expected and out.get("queue") not in expected["queue_in"]:
        return False
    if "urgency_in" in expected and out.get("urgency") not in expected["urgency_in"]:
        return False
    if "summary_mentions" in expected:
        summary = (out.get("summary") or "").casefold()
        for group in expected["summary_mentions"]:
            if not any(word.casefold() in summary for word in group):
                return False
    return True
