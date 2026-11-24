"""Structural and reference grader for triage_ticket. It checks only what a case's `expected` names:

  queue        list of queues, any of which is right
  urgency      list of urgencies, any of which is right
  summary_has  list of groups of words; the summary must hold one word of every group
"""


def grade(case, result):
    out = result["output"]
    expected = case["expected"]
    if "queue" in expected and out.get("queue") not in expected["queue"]:
        return False
    if "urgency" in expected and out.get("urgency") not in expected["urgency"]:
        return False
    if "summary_has" in expected:
        summary = (out.get("summary") or "").lower()
        for group in expected["summary_has"]:
            if not any(word.lower() in summary for word in group):
                return False
    return True
