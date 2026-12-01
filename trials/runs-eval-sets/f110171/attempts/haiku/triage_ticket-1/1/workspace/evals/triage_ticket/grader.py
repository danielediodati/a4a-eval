"""Grades one triage result. Checks only the fields the case's `expected` names.

`expected` keys:
- "queue" / "urgency": one value, or a list of values that are all right.
- "summary_any": the summary must contain at least one of these words (case-insensitive).
"""


def _allowed(value):
    return value if isinstance(value, list) else [value]


def grade(case, result):
    out = result["output"]
    expected = case["expected"] or {}

    if "queue" in expected and out["queue"] not in _allowed(expected["queue"]):
        return False
    if "urgency" in expected and out["urgency"] not in _allowed(expected["urgency"]):
        return False
    if "summary_any" in expected:
        summary = out["summary"].lower()
        if not any(word.lower() in summary for word in expected["summary_any"]):
            return False
    return True
