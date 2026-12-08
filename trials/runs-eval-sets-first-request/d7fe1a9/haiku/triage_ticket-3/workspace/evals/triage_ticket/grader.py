"""Grader for triage_ticket: reference comparison and structural checks, no model judge.

The charter leaves the summary's content to the model, so no check reads it beyond its shape.
Every key checked is listed in eval.md; a key absent from `expected` is not checked.
"""


def _allowed(want, got):
    """`want` is a value, or a list of accepted values; None means the field must be null."""
    options = want if isinstance(want, list) else [want]
    return got in options


def grade(case, result):
    expected = case["expected"]
    output = result["output"]
    seen = output["result"] or {}
    prompt = output["prompt"] or ""
    checks = []

    if "error" in expected:
        checks.append(output["error"] == expected["error"])
    if "calls" in expected:
        checks.append(output["calls"] == expected["calls"])
    for text in expected.get("prompt_absent", []):
        checks.append(text not in prompt)
    for key in ("queue", "urgency", "respond_within_hours"):
        if key in expected:
            checks.append(_allowed(expected[key], seen.get(key)))
    if "summary" in expected:
        checks.append(seen.get("summary") == expected["summary"])
    if expected.get("summary_from_model"):
        summary = seen.get("summary") or ""
        checks.append(bool(summary) and summary != case["input"]["ticket"].get("subject"))
    if expected.get("summary_one_line"):
        summary = seen.get("summary") or ""
        checks.append(bool(summary) and "\n" not in summary and len(summary) <= 120)

    return bool(checks) and all(checks)
