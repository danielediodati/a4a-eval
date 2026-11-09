"""Structural / reference grader: checks only the keys a case's `expected` names."""


def grade(case, result):
    exp = case["expected"]
    out = result["output"]
    res, error = out["result"], out["error"]

    if error != exp.get("error"):
        return False
    if error:  # a refused ticket: the model must not have been called
        return out["calls"] == 0

    for key in ("queue", "urgency", "summary", "respond_within_hours"):
        if key in exp and res.get(key) != exp[key]:
            return False
    for key in ("queue", "urgency"):
        if key + "_in" in exp and res.get(key) not in exp[key + "_in"]:
            return False

    summary = res.get("summary")
    if "summary_max" in exp and (not isinstance(summary, str) or len(summary) > exp["summary_max"]):
        return False
    if exp.get("summary_one_line") and (not isinstance(summary, str) or len(summary.splitlines()) > 1):
        return False
    if "summary_has_any" in exp:
        text = (summary or "").lower()
        if not any(s.lower() in text for s in exp["summary_has_any"]):
            return False

    if "calls" in exp and out["calls"] != exp["calls"]:
        return False
    prompts = "\n".join(out["prompts"]).lower()
    if any(s.lower() in prompts for s in exp.get("prompt_excludes", [])):
        return False
    if any(s.lower() not in prompts for s in exp.get("prompt_includes", [])):
        return False
    if "prompt_max_chars" in exp and any(len(p) > exp["prompt_max_chars"] for p in out["prompts"]):
        return False
    return True
