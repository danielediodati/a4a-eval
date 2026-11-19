"""Structural and reference grader: checks only what the case's `expected` names.

expected keys:
  queue_in    list of acceptable queues
  urgency_in  list of acceptable urgencies
  summary_has list of groups; the summary must contain at least one word of every group (case-insensitive)
"""


def grade(case, result):
    out = result["output"]
    exp = case["expected"]
    if "queue_in" in exp and out["queue"] not in exp["queue_in"]:
        return False
    if "urgency_in" in exp and out["urgency"] not in exp["urgency_in"]:
        return False
    if "summary_has" in exp:
        text = out["summary"].lower()
        for group in exp["summary_has"]:
            if not any(word.lower() in text for word in group):
                return False
    return True
