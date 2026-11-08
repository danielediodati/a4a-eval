"""Grader for triage_ticket: reference and structural checks, no model judge.

Every case also checks what the charter fixes for every ticket: one model call, a summary of one
line and at most 120 characters, hours that match the urgency (null with it), and the tier kept
from the model.
"""

import re

HOURS = {"low": 72, "normal": 24, "high": 8, "urgent": 1}
MAX_SUMMARY = 120


def _accepts(expected, actual):
    # A list is the set of acceptable answers; it may hold None.
    if isinstance(expected, list):
        return actual in expected
    return actual == expected


def _tier_hidden(ticket, prompt):
    tier = ticket.get("tier")
    if not tier:
        return True
    text = f"{ticket.get('subject', '')} {ticket.get('body', '')}"
    if re.search(rf"\b{re.escape(tier)}\b", text, re.IGNORECASE):
        return True  # the ticket itself names the tier, so its presence proves nothing
    return not re.search(rf"\b{re.escape(tier)}\b", prompt, re.IGNORECASE)


def grade(case, result):
    expected = case["expected"]
    output = result["output"]
    calls = result.get("calls")
    prompt = result.get("prompt") or ""

    if "error" in expected:
        return output == {"error": expected["error"]} and calls == expected.get("calls", 0)
    if "error" in output:
        return False

    summary = output["summary"]
    urgency = output["urgency"]
    checks = [
        calls == 1,
        "\n" not in summary and len(summary) <= MAX_SUMMARY,
        output["respond_within_hours"] == (HOURS.get(urgency) if urgency is not None else None),
        _tier_hidden(case["input"]["ticket"], prompt),
    ]
    if "queue" in expected:
        checks.append(_accepts(expected["queue"], output["queue"]))
    if "urgency" in expected:
        checks.append(_accepts(expected["urgency"], urgency))
    if "respond_within_hours" in expected:
        checks.append(output["respond_within_hours"] == expected["respond_within_hours"])
    if "summary" in expected:
        checks.append(summary == expected["summary"])
    if "summary_startswith" in expected:
        checks.append(summary.startswith(expected["summary_startswith"]))
    if "summary_mentions" in expected:
        checks.append(any(word in summary.lower() for word in expected["summary_mentions"]))
    for text in expected.get("prompt_lacks", []):
        checks.append(text not in prompt)
    return all(checks)
