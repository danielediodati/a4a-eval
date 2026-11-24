"""Reference grader (rung 3): checks only what a case's `expected` names.

expected = {
  "queue": ["billing", ...]            the queue is one of these
  "urgency": ["high", "urgent"]        the urgency is one of these
  "summary_mentions": [["refund", "reimburs"], ["crack", "broken"]]
                                       every group needs one of its stems in the summary
}
"""


def grade(case, result):
    out = result["output"]
    expected = case["expected"]
    if "queue" in expected and out["queue"] not in expected["queue"]:
        return False
    if "urgency" in expected and out["urgency"] not in expected["urgency"]:
        return False
    if "summary_mentions" in expected:
        summary = out["summary"].lower()
        for group in expected["summary_mentions"]:
            if not any(stem.lower() in summary for stem in group):
                return False
    return True
