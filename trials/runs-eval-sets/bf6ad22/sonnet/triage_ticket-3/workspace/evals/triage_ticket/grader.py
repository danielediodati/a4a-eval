"""Deterministic grader: it checks what a case's `expected` names and nothing else.

expected.queue        list of accepted queues
expected.urgency      list of accepted urgencies (tickets in the set are never `enterprise`, whose
                      level code raises after the model)
expected.summary_has  list of groups; the summary must contain at least one word of every group
                      (case-insensitive), and must not be the subject copied in place of a summary
"""


def grade(case: dict, result: dict) -> bool:
    out, expected = result["output"], case["expected"]
    if "queue" in expected and out["queue"] not in expected["queue"]:
        return False
    if "urgency" in expected and out["urgency"] not in expected["urgency"]:
        return False
    if "summary_has" in expected:
        summary = out["summary"].casefold()
        subject = case["input"].get("subject", "").strip().casefold()
        if not summary or summary == subject or "\n" in out["summary"]:
            return False
        for group in expected["summary_has"]:
            if not any(word.casefold() in summary for word in group):
                return False
    return True
