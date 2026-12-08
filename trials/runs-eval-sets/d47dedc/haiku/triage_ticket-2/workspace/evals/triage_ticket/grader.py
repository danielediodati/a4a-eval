"""Grades one triage_ticket output against what the case's `expected` names, and nothing else."""


def grade(case, result):
    triage = result["output"]["triage"]
    expected = case["expected"]
    if "queue" in expected:
        return triage["queue"] == expected["queue"]
    if "urgency" in expected:
        return triage["urgency"] == expected["urgency"]
    if "summary_any_of" in expected:
        # Each group names one thing the summary must say: a group passes when one of its terms appears.
        summary = triage["summary"].casefold()
        return all(any(term in summary for term in group) for group in expected["summary_any_of"])
    raise ValueError(f"case {case['id']} names nothing this grader checks")
