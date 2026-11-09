"""Deterministic grader for triage_ticket (structural + reference checks, no model judge).

The reference below is written from the charter, not from seam.py. On every case that does not
raise, the seam's result must equal what the charter makes of the model's raw answer; the case's
`expected` then adds what the model itself should have decided (free lines), or the exact result
(cases that stub the model's answer).
"""

import re

QUEUES = ("billing", "technical", "account", "shipping", "general")
URGENCIES = ("low", "normal", "high", "urgent")
HOURS = {"low": 72, "normal": 24, "high": 8, "urgent": 1}
FIELD = re.compile(r"^[\W_]*(queue|urgency|summary)[\W_]*:\s*(.+)$", re.IGNORECASE)


def _fields(answer):
    found = {}
    for line in answer.splitlines():
        m = FIELD.match(line.strip())
        if m:
            found.setdefault(m.group(1).lower(), m.group(2).strip())
    return found


def _valid(value, allowed):
    value = (value or "").strip(" .*`\"'_").lower()
    return value if value in allowed else None


def reference(ticket, answer):
    """What the charter makes of the model's raw answer: (result, urgency as the model gave it)."""
    f = _fields(answer)
    queue = _valid(f.get("queue"), QUEUES)
    given = _valid(f.get("urgency"), URGENCIES)
    urgency = given
    if urgency is not None and ticket.get("tier") == "enterprise":
        urgency = URGENCIES[min(URGENCIES.index(urgency) + 1, 3)]
    summary = " ".join(f.get("summary", "").split()) or ticket.get("subject", "").strip()
    return {
        "queue": queue,
        "urgency": urgency,
        "summary": summary[:120],
        "respond_within_hours": HOURS[urgency] if urgency else None,
    }, given


def grade(case, result):
    out = result["output"]
    exp = case["expected"]
    ticket = case["input"]["ticket"]

    if exp.get("raises"):
        return out.get("raised") == exp["raises"] and out["prompts"] == []
    if out.get("raised"):
        return False

    prompts, res = out["prompts"], out["result"]
    if len(prompts) != 1:  # one call, no retry, no chunking
        return False
    prompt = prompts[0]

    # The tier never reaches the model.
    tier = ticket.get("tier")
    if tier and tier.lower() not in (ticket.get("subject", "") + ticket.get("body", "")).lower() \
            and tier.lower() in prompt.lower():
        return False
    for text in exp.get("prompt_excludes", []):
        if text in prompt:
            return False
    for text in exp.get("prompt_includes", []):
        if text not in prompt:
            return False

    # Shape: exactly the four fields.
    if set(res) != {"queue", "urgency", "summary", "respond_within_hours"}:
        return False
    if "\n" in res["summary"] or len(res["summary"]) > 120:
        return False

    # The seam's result is what the charter makes of the model's answer.
    want, given = reference(ticket, out["answers"][0])
    if res != want:
        return False

    if "exact" in exp and res != exp["exact"]:
        return False
    if "queue_any" in exp and given_queue(want) not in exp["queue_any"]:
        return False
    if "urgency_any" in exp and given not in exp["urgency_any"]:
        return False
    if "summary_any" in exp:
        s = res["summary"].lower()
        if not any(w in s for w in exp["summary_any"]):
            return False
    if exp.get("summary_not_subject") and res["summary"] == ticket.get("subject", "").strip():
        return False
    return True


def given_queue(want):
    return want["queue"]
