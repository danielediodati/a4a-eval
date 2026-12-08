"""Grades one triage output on what the case's `expected` names, and nothing else.

- "queue": the queue must be this one.
- "urgency_in": the urgency must be one of these levels (where the charter leaves the level to the model
  and two levels are defensible, both are listed).
- "summary_has": a list of groups; each group is a list of alternative terms, and the summary, lower-cased,
  must contain at least one term of every group. It checks that the key facts are named, not the wording.
"""


def grade(case, result):
    out = result["output"]
    expected = case["expected"]
    if "queue" in expected:
        return out["queue"] == expected["queue"]
    if "urgency_in" in expected:
        return out["urgency"] in expected["urgency_in"]
    if "summary_has" in expected:
        text = out["summary"].lower()
        return all(any(term in text for term in group) for group in expected["summary_has"])
    raise ValueError(f"case {case['id']} expects none of queue, urgency_in, summary_has")
