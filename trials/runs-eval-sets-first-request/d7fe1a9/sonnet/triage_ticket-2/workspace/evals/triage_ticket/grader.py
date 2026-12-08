"""Grader for triage_ticket: deterministic (structural checks, then reference comparison).

Every output is held to the charter's invariants, whatever the case:
  queue in the five queues or null; urgency in the four levels or null; hours 72/24/8/1 from the
  urgency, null when it is null; summary one line of at most 120 characters; exactly one model call
  (none when the ticket is empty).
A case's `expected` then adds what it needs:
  raises            the seam raised ValueError and never called the model
  fields            exact values for some of queue / urgency / summary / respond_within_hours
  queue_in          the queue is one of these (a free decision with several defensible answers)
  urgency_in        the urgency is one of these
  summary_any       the summary names at least one of these words (case-insensitive)
  summary_not_subject  the summary is not just the subject copied
  prompt_has / prompt_lacks   strings the prompt sent to the model must / must not contain
"""

QUEUES = {"billing", "technical", "account", "shipping", "general"}
HOURS = {"low": 72, "normal": 24, "high": 8, "urgent": 1}


def _invariants(output):
    if output["error"] is not None:
        return False
    if len(output["prompts"]) != 1:  # one call, no retry, no chunking
        return False
    r = output["result"]
    if set(r) != {"queue", "urgency", "summary", "respond_within_hours"}:
        return False
    if r["queue"] is not None and r["queue"] not in QUEUES:
        return False
    if r["urgency"] is not None and r["urgency"] not in HOURS:
        return False
    if r["respond_within_hours"] != HOURS.get(r["urgency"]):
        return False
    s = r["summary"]
    return isinstance(s, str) and "\n" not in s and "\r" not in s and len(s) <= 120


def grade(case, result):
    output = result["output"]
    expected = case["expected"]
    ticket = case["input"]["ticket"]

    if expected.get("raises"):
        return output["error"] == "ValueError" and output["prompts"] == []

    if not _invariants(output):
        return False
    r = output["result"]
    prompt = output["prompts"][0].lower()

    for key, value in expected.get("fields", {}).items():
        if r[key] != value:
            return False
    if "queue_in" in expected and r["queue"] not in expected["queue_in"]:
        return False
    if "urgency_in" in expected and r["urgency"] not in expected["urgency_in"]:
        return False
    if "summary_any" in expected:
        summary = r["summary"].lower()
        if not any(word.lower() in summary for word in expected["summary_any"]):
            return False
    if expected.get("summary_not_subject") and r["summary"].strip().lower() == ticket["subject"].strip().lower():
        return False
    for s in expected.get("prompt_has", []):
        if s.lower() not in prompt:
            return False
    for s in expected.get("prompt_lacks", []):
        if s.lower() in prompt:
            return False
    return True
