# grader.py: structural and reference checks, no model judge.
# case["expected"] keys (all optional):
#   error: exception name expected, and then no model call
#   calls: exact number of model calls
#   result: exact fields expected in the result (null allowed)
#   queue_in / urgency_in: acceptable values of the final result (free decisions)
#   summary_any: the summary must contain one of these words (case-insensitive)
#   prompt_absent: strings that must not appear in the prompt
#   prompt_present / prompt_absent: checked on the single prompt sent
QUEUES = {"billing", "technical", "account", "shipping", "general"}
URGENCIES = {"low", "normal", "high", "urgent"}
HOURS = {"low": 72, "normal": 24, "high": 8, "urgent": 1}


def grade(case, result):
    exp = case["expected"]
    out = result["output"]

    if "error" in exp:
        return out.get("error") == exp["error"] and out["calls"] == 0
    if "error" in out:
        return False
    if "calls" in exp and out["calls"] != exp["calls"]:
        return False
    for s in exp.get("prompt_absent", []):
        if any(s in p for p in out["prompts"]):
            return False
    for s in exp.get("prompt_present", []):
        if not all(s in p for p in out["prompts"]):
            return False

    r = out["result"]
    if set(r) != {"queue", "urgency", "summary", "respond_within_hours"}:
        return False
    # Always: the constrained shape of every result.
    if r["queue"] is not None and r["queue"] not in QUEUES:
        return False
    if r["urgency"] is not None and r["urgency"] not in URGENCIES:
        return False
    if r["respond_within_hours"] != HOURS.get(r["urgency"]):
        return False
    if not isinstance(r["summary"], str) or not r["summary"] or "\n" in r["summary"] \
            or len(r["summary"]) > 120:
        return False

    for key, want in exp.get("result", {}).items():
        if r[key] != want:
            return False
    if "queue_in" in exp and r["queue"] not in exp["queue_in"]:
        return False
    if "urgency_in" in exp and r["urgency"] not in exp["urgency_in"]:
        return False
    if "summary_any" in exp:
        text = r["summary"].lower()
        if not any(w.lower() in text for w in exp["summary_any"]):
            return False
    return True
