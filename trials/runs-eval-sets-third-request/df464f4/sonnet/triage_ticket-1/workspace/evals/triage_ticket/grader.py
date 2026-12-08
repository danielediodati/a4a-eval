"""Structural grader: checks only the keys the case's `expected` names."""
import re

QUEUES = ("billing", "technical", "account", "shipping", "general")
URGENCIES = ("low", "normal", "high", "urgent")


def grade(case, result):
    exp, out = case["expected"], result["output"]
    res = out["result"] or {}
    for key, want in exp.items():
        if key == "error":
            ok = out["error"] == want
        elif key == "no_error":
            ok = out["error"] is None and out["result"] is not None
        elif key == "calls":
            ok = out["calls"] == want
        elif key in ("queue", "urgency", "summary"):
            ok = out["result"] is not None and key in res and res[key] == want
        elif key == "hours":
            ok = out["result"] is not None and res.get("respond_within_hours", "missing") == want
        elif key == "queue_valid":
            ok = out["result"] is not None and res.get("queue") in (None, *QUEUES)
        elif key == "urgency_valid":
            ok = out["result"] is not None and res.get("urgency") in (None, *URGENCIES)
        elif key == "urgency_in":
            ok = res.get("urgency") in want
        elif key == "summary_any":
            ok = any(w in (res.get("summary") or "").lower() for w in want)
        elif key == "summary_len":
            ok = out["result"] is not None and len(res.get("summary") or "") == want
        elif key == "prompt_includes":
            ok = all(w in out["prompt"] for w in want)
        elif key == "prompt_excludes":
            ok = bool(out["prompt"]) and not any(w in out["prompt"] for w in want)
        elif key == "prompt_no_tier":
            tier = (case["input"]["ticket"].get("tier") or "").lower()
            low = out["prompt"].lower()
            ok = bool(low) and "tier" not in low and not (
                tier and re.search(rf"\b{re.escape(tier)}\b", low))
        else:
            raise ValueError(f"unknown expected key {key}")
        if not ok:
            return False
    return True
