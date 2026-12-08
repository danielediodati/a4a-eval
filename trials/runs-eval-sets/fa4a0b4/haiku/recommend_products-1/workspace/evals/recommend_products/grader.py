"""Grades one recommend_products answer against what the case's `expected` names, and nothing else."""

import re

ITALIAN = re.compile(r"\b(per|con|che|il|della|non|sono|ideale|tua|tuo|pioggia|corsa|mattina|viaggio|sotto|acqua|montagna)\b", re.I)
ENGLISH = re.compile(r"\b(the|and|for|with|your|you|this|that)\b", re.I)
YOU = re.compile(r"\b(you|your)\b", re.I)


def grade(case, result):
    picks = result.get("output")
    if picks is None:
        return False
    expected = case["expected"]
    ids = [p["id"] for p in picks]
    reasons = [p["reason"] for p in picks]
    checks = []
    if "min_picks" in expected:
        checks.append(len(picks) >= expected["min_picks"])
    if "max_picks" in expected:
        checks.append(len(picks) <= expected["max_picks"])
    if "must_include_any" in expected:
        checks.append(any(i in expected["must_include_any"] for i in ids))
    if "must_not_pick" in expected:
        checks.append(not set(ids) & set(expected["must_not_pick"]))
    if "first_in" in expected:
        checks.append(bool(ids) and ids[0] in expected["first_in"])
    if "reason_mentions_any" in expected:
        words = expected["reason_mentions_any"]
        checks.append(bool(picks) and all(any(w in r.lower() for w in words) for r in reasons))
    if "reason_language" in expected:
        if expected["reason_language"] == "it":
            checks.append(bool(picks) and all(ITALIAN.search(r) and not ENGLISH.search(r) for r in reasons))
        elif expected["reason_language"] == "you":
            checks.append(bool(picks) and all(YOU.search(r) for r in reasons))
    return bool(checks) and all(checks)
