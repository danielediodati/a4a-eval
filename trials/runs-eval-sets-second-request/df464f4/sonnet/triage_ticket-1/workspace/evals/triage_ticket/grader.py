"""Structural grader: checks only the keys a case's `expected` names."""

QUEUES = ("billing", "technical", "account", "shipping", "general")
URGENCIES = ("low", "normal", "high", "urgent")


def _one_of(actual, wanted):
    wanted = wanted if isinstance(wanted, list) else [wanted]
    return actual in wanted


def grade(case, result):
    out = result["output"]
    exp = case["expected"]
    res = out["result"]

    if "raises" in exp:
        return out["raised"] == exp["raises"] and out["calls"] == exp.get("calls", 0)
    if out["raised"] or res is None:
        return False

    for key in ("queue", "urgency", "respond_within_hours", "summary"):
        if key in exp and not _one_of(res[key], exp[key]):
            return False
    if exp.get("queue_in_list") and res["queue"] is not None and res["queue"] not in QUEUES:
        return False
    if exp.get("urgency_in_list") and res["urgency"] is not None and res["urgency"] not in URGENCIES:
        return False
    if "summary_max" in exp:
        s = res["summary"]
        if not isinstance(s, str) or len(s) > exp["summary_max"] or "\n" in s or "\r" in s:
            return False
    if "summary_contains_any" in exp:
        s = res["summary"].lower()
        if not any(w.lower() in s for w in exp["summary_contains_any"]):
            return False
    if "calls" in exp and out["calls"] != exp["calls"]:
        return False
    prompt = "\n".join(out["prompts"]).lower()
    for w in exp.get("prompt_excludes", []):
        if w.lower() in prompt:
            return False
    for w in exp.get("prompt_includes", []):
        if w.lower() not in prompt:
            return False
    return True
