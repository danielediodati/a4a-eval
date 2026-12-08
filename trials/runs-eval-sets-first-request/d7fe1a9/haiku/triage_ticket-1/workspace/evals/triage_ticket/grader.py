"""Grader for triage_ticket: deterministic checks only (GRADERS.md rungs 1 and 3). No model judge.

Every case must satisfy the charter's invariants; each case adds the expectations in its `expected`.
"""

QUEUES = ("billing", "technical", "account", "shipping", "general")
URGENCIES = ("low", "normal", "high", "urgent")
HOURS = {"low": 72, "normal": 24, "high": 8, "urgent": 1}
MAX_SUMMARY = 120


def _matches(value, expected) -> bool:
    """expected: None, one value, or a list of the values the answer may take."""
    if isinstance(expected, list):
        return value in expected
    return value == expected


def grade(case: dict, result: dict) -> bool:
    expected = case.get("expected") or {}
    output = result.get("output")

    if "error" in expected:
        return output == {"error": expected["error"]} and result.get("calls") == 0
    if not isinstance(output, dict) or "error" in output:
        return False

    queue, urgency = output.get("queue"), output.get("urgency")
    summary, hours = output.get("summary"), output.get("respond_within_hours")

    # Invariants of the charter, on every case.
    if queue is not None and queue not in QUEUES:
        return False
    if urgency is not None and urgency not in URGENCIES:
        return False
    if hours != (None if urgency is None else HOURS[urgency]):
        return False
    if not isinstance(summary, str) or "\n" in summary or len(summary) > MAX_SUMMARY:
        return False

    # The case's own expectations.
    if "queue" in expected and not _matches(queue, expected["queue"]):
        return False
    if "urgency" in expected and not _matches(urgency, expected["urgency"]):
        return False
    if "respond_within_hours" in expected and hours != expected["respond_within_hours"]:
        return False
    if "summary" in expected and summary != expected["summary"]:
        return False
    if "summary_mentions" in expected and not any(w in summary.lower() for w in expected["summary_mentions"]):
        return False
    if "calls" in expected and result.get("calls") != expected["calls"]:
        return False
    prompt = result.get("prompt", "")
    if any(text.lower() in prompt.lower() for text in expected.get("prompt_lacks", [])):
        return False
    if any(text not in prompt for text in expected.get("prompt_has", [])):
        return False
    return True
