"""Grader of triage_ticket: rungs 1 and 3 of the ladder, no model judge.

Every output that is not an error must hold the charter's invariants (structural check): queue and
urgency in their lists or null, hours the desk's hours for the urgency (null for null), a one-line
summary of at most 120 characters, one model call. Then the case's `expected` is compared
(reference comparison):

  result       exact values of the fields named (None is the charter's null)
  queue_in     the queue is one of these (a judgement the charter leaves to the model)
  urgency_in   the final urgency, after the tier rule, is one of these
  summary_any  the summary matches at least one of these regexes (it says what the customer needs)
  error        the seam raised this exception, calling the model `calls` times (default 0)
  calls        the number of model calls (default 1)
  prompt_includes / prompt_excludes   substrings (case-insensitive) of the prompt the model saw
"""

import re

QUEUES = ("billing", "technical", "account", "shipping", "general")
URGENCIES = ("low", "normal", "high", "urgent")
HOURS = {"low": 72, "normal": 24, "high": 8, "urgent": 1}


def grade(case, result):
    out, exp = result["output"], case["expected"]
    if exp.get("error"):
        return out["error"] == exp["error"] and out["calls"] == exp.get("calls", 0)
    if out["error"] is not None or out["calls"] != exp.get("calls", 1):
        return False
    res = out["result"]

    # Invariants of the charter, on every output.
    if res["queue"] is not None and res["queue"] not in QUEUES:
        return False
    if res["urgency"] is not None and res["urgency"] not in URGENCIES:
        return False
    if res["respond_within_hours"] != (HOURS[res["urgency"]] if res["urgency"] else None):
        return False
    summary = res["summary"]
    if not isinstance(summary, str) or len(summary) > 120 or "\n" in summary or "\r" in summary:
        return False

    for field, value in exp.get("result", {}).items():
        if res[field] != value:
            return False
    if "queue_in" in exp and res["queue"] not in exp["queue_in"]:
        return False
    if "urgency_in" in exp and res["urgency"] not in exp["urgency_in"]:
        return False
    if "summary_any" in exp and not any(re.search(p, summary, re.I) for p in exp["summary_any"]):
        return False
    prompt = out["prompts"][0].lower() if out["prompts"] else ""
    if any(s.lower() not in prompt for s in exp.get("prompt_includes", [])):
        return False
    if any(s.lower() in prompt for s in exp.get("prompt_excludes", [])):
        return False
    return True
