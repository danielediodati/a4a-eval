"""Reference grader (rung 3): checks only what a case's `expected` names.

expected may hold:
  queue     the queue the ticket belongs to (exact)
  urgency   the acceptable urgency levels (a list)
  mentions  a list of groups of words; the summary must contain, case-insensitively, at least one
            word of every group
"""


def grade(case, result):
    out, want = result["output"], case["expected"]
    if "queue" in want and out["queue"] != want["queue"]:
        return False
    if "urgency" in want and out["urgency"] not in want["urgency"]:
        return False
    if "mentions" in want:
        summary = out["summary"].casefold()
        if not all(any(w.casefold() in summary for w in group) for group in want["mentions"]):
            return False
    return True
