"""Deterministic grader (structural and reference checks) for triage_ticket.

`expected` of a case may hold:
  queue, urgency, respond_within_hours   a value or a list of acceptable values (null = None)
  summary                                the exact summary
  summary_any                            the summary holds at least one of these words (lowercase)
  prompts                                the number of model calls
  prompt_excludes / prompt_includes      strings absent from / present in the prompt sent
  raises                                 "ValueError": the call must raise it, before any model call
On every case that does not raise, the contract is also checked: queue and urgency valid or null,
hours follow the urgency, the summary is one line of at most 120 characters.
"""

QUEUES = ("billing", "technical", "account", "shipping", "general")
URGENCIES = ("low", "normal", "high", "urgent")
HOURS = {"low": 72, "normal": 24, "high": 8, "urgent": 1, None: None}


def _ok(value, wanted):
    return value in (wanted if isinstance(wanted, list) else [wanted])


def grade(case, result):
    out, exp = result["output"], case["expected"]
    prompts = out["prompts"]
    if exp.get("raises"):
        return out.get("raised") == exp["raises"] and not prompts
    if "raised" in out:
        return False
    r = out["result"]
    if r["queue"] is not None and r["queue"] not in QUEUES:
        return False
    if r["urgency"] is not None and r["urgency"] not in URGENCIES:
        return False
    if r["respond_within_hours"] != HOURS[r["urgency"]]:
        return False
    s = r["summary"]
    if not isinstance(s, str) or "\n" in s or len(s) > 120:
        return False
    for key in ("queue", "urgency", "respond_within_hours"):
        if key in exp and not _ok(r[key], exp[key]):
            return False
    if "summary" in exp and s != exp["summary"]:
        return False
    if "summary_any" in exp and not any(w in s.lower() for w in exp["summary_any"]):
        return False
    if "prompts" in exp and len(prompts) != exp["prompts"]:
        return False
    if any(t in p for p in prompts for t in exp.get("prompt_excludes", [])):
        return False
    if not all(any(t in p for p in prompts) for t in exp.get("prompt_includes", [])):
        return False
    return True
