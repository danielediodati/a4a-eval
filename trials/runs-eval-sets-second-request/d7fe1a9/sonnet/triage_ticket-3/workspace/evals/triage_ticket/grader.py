"""Structural and reference grader for triage_ticket. No model judge: every criterion is a check on
the returned dict, or on the prompts the seam sent.

Always checked (the constrained lines of the charter), whatever the case:
  queue in the five queues or null; urgency in the four levels or null; hours from the urgency
  (72, 24, 8, 1), null when the urgency is null; summary one line of at most 120 characters;
  exactly one model call.
Per case, `expected` may add:
  error             "ValueError": the ticket is refused before any model call
  exact             the full returned dict
  queue_in / urgency_in   the free decisions: any of these values passes
  summary_any       the summary mentions at least one of these words (case-insensitive)
  summary_nonempty  the summary is not blank
  prompt_present / prompt_absent   strings that must / must not occur in the prompt sent
"""

QUEUES = ("billing", "technical", "account", "shipping", "general")
URGENCIES = ("low", "normal", "high", "urgent")
HOURS = {"low": 72, "normal": 24, "high": 8, "urgent": 1, None: None}


def grade(case, result):
    out = result["output"]
    expected = case["expected"]
    prompts = out["prompts"]

    if expected.get("error"):
        return out["error"] == expected["error"] and out["result"] is None and prompts == []

    r = out["result"]
    if out["error"] or r is None or len(prompts) != 1:
        return False
    if r["queue"] is not None and r["queue"] not in QUEUES:
        return False
    if r["urgency"] is not None and r["urgency"] not in URGENCIES:
        return False
    if r["respond_within_hours"] != HOURS[r["urgency"]]:
        return False
    s = r["summary"]
    if not isinstance(s, str) or len(s) > 120 or "\n" in s or "\r" in s:
        return False

    if "exact" in expected and r != expected["exact"]:
        return False
    if "queue_in" in expected and r["queue"] not in expected["queue_in"]:
        return False
    if "urgency_in" in expected and r["urgency"] not in expected["urgency_in"]:
        return False
    if "summary_any" in expected and not any(w.lower() in s.lower() for w in expected["summary_any"]):
        return False
    if expected.get("summary_nonempty") and not s.strip():
        return False
    if any(p not in prompts[0] for p in expected.get("prompt_present", [])):
        return False
    if any(p in prompts[0].lower() if p.islower() else p in prompts[0] for p in expected.get("prompt_absent", [])):
        return False
    return True
