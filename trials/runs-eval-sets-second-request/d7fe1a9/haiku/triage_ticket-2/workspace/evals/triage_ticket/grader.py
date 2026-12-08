"""Grader for triage_ticket. Deterministic: rung 1 and 3 of GRADERS.md, no model judge.

The charter's constrained lines and mechanical steps are checked against an oracle written from the
charter and applied to the model's raw answer, not to the seam's code: a field the model gave validly
is kept, one it did not is null, the enterprise raise is one level, hours follow the urgency, the
summary is one line of at most 120 characters, the subject when the model gave none.
The free judgements (queue, urgency) are checked against the case's `expected` lists, where a case
gives them: a list holds the values a reasonable desk would accept, and null where null is accepted.
"""

import re

QUEUES = ("billing", "technical", "account", "shipping", "general")
URGENCIES = ("low", "normal", "high", "urgent")
HOURS = {"low": 72, "normal": 24, "high": 8, "urgent": 1}
SUMMARY_MAX = 120

LINE = re.compile(r"^[\s*_`#>\-]*(queue|urgency|summary)[\s*_`]*:[\s*_`]*(.*)$", re.IGNORECASE)


def _read_fields(raw: str) -> dict:
    """The first line of each field, whatever its case or markers, as the charter reads the answer."""
    found = {}
    for line in raw.splitlines():
        match = LINE.match(line)
        if match:
            found.setdefault(match.group(1).lower(), match.group(2))
    return found


def _valid(value, allowed):
    """The field's value when the model gave a listed one, else None (never a default)."""
    if value is None:
        return None
    value = value.strip(" .*`\"'").lower()
    return value if value in allowed else None


def oracle(ticket: dict, raw: str) -> dict:
    """What the charter says the output must be, given the ticket and the model's raw answer."""
    fields = _read_fields(raw)
    subject = ticket.get("subject", "").strip()
    queue = _valid(fields.get("queue"), QUEUES)
    urgency = _valid(fields.get("urgency"), URGENCIES)
    if ticket.get("tier") == "enterprise" and urgency is not None:
        urgency = URGENCIES[min(URGENCIES.index(urgency) + 1, len(URGENCIES) - 1)]
    summary = " ".join(fields.get("summary", "").split()) or subject
    return {
        "queue": queue,
        "urgency": urgency,
        "summary": summary[:SUMMARY_MAX],
        "respond_within_hours": HOURS[urgency] if urgency is not None else None,
    }


def grade(case: dict, result: dict) -> bool:
    expected = case.get("expected") or {}
    output = result["output"]

    if "error" in expected:  # a ticket with neither subject nor body: refused before any model call
        return output == {"error": expected["error"]} and result["calls"] == 0

    if not isinstance(output, dict) or "error" in output:
        return False
    ticket = case["input"]["ticket"]

    # Budget and mechanical steps: one call, the body up to the cap and no further, no tier in the prompt.
    if result["calls"] != 1 or len(result["raw"]) != 1:
        return False
    prompt = result["prompts"][0]
    body = ticket.get("body", "").strip()
    cap = result["cap"]
    if body[:cap] not in prompt:
        return False
    hidden = case["input"].get("hidden")
    if hidden and body.find(hidden) >= cap and hidden in prompt:
        return False
    if re.search(r"\b(tier|enterprise)\b", prompt, re.IGNORECASE):
        return False

    # Constrained lines and charter oracle, on the raw answer.
    want = oracle(ticket, result["raw"][0])
    if output != want:
        return False
    if len(output["summary"]) > SUMMARY_MAX or "\n" in output["summary"]:
        return False

    # Free judgements, where the case gives the accepted values.
    for key in ("queue", "urgency"):
        if key in expected and output.get(key) not in expected[key]:
            return False
    return True
