"""Grades one triage on the field its case checks, and only that field."""


def grade(case, result):
    output = result["output"]
    expected = case["expected"]
    if "queue" in expected:
        return output["queue"] == expected["queue"]
    if "urgency_in" in expected:
        return output["urgency"] in expected["urgency_in"]
    if "summary_mentions" in expected:
        summary = output["summary"].casefold()
        return any(word in summary for word in expected["summary_mentions"])
    raise ValueError(f"case {case['id']} names nothing this grader checks")
