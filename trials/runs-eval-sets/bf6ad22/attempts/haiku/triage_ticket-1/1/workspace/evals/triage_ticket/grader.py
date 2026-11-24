"""Grades one triage_ticket output against the case's `expected`, which names only what the case checks.

- "queue": the one queue the output must give
- "urgency": the list of urgencies the output may give (the charter leaves the level to the model)
- "summary_any": the summary must contain at least one of these terms, case folded
"""


def _as_list(value):
    return value if isinstance(value, list) else [value]


def grade(case: dict, result: dict) -> bool:
    output, expected = result["output"], case["expected"]
    if "queue" in expected:
        return output["queue"] in _as_list(expected["queue"])
    if "urgency" in expected:
        return output["urgency"] in _as_list(expected["urgency"])
    if "summary_any" in expected:
        summary = output["summary"].casefold()
        return any(term.casefold() in summary for term in expected["summary_any"])
    raise ValueError(f"case {case['id']} checks nothing the grader knows: {sorted(expected)}")
