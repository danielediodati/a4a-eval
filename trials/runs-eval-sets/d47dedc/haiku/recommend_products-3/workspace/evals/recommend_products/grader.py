"""Grader for the recommend_products eval set.

Deterministic checks read the picks the seam returned, and check only what a case's `expected` names:
  includes_any  at least one of these ids is picked
  excludes      none of these ids is picked
  first         the first pick is one of these ids (and there is a pick)
  count         [min, max] picks
A case with a `rubric` and no deterministic check is graded by a model judge: a Claude model other
than the seam's, called through the claude CLI, each criterion answered yes with a quote from the output.
"""

import os

# The judge: a Claude model other than the seam's (Haiku 5.5), called through the claude CLI.
os.environ.setdefault("EDD_JUDGE_MODEL", "claude-sonnet-5-5")
os.environ.setdefault("EDD_JUDGE_BASE_URL", "claude-cli")

from judge import judge  # noqa: E402  (evals/ is on sys.path when the runner loads this file)


def grade(case: dict, result: dict) -> bool:
    expected = case.get("expected") or {}
    picks = result.get("picks") or []
    ids = [p["id"] for p in picks]

    if "includes_any" in expected and not set(ids) & set(expected["includes_any"]):
        return False
    if "excludes" in expected and set(ids) & set(expected["excludes"]):
        return False
    if "first" in expected and not (ids and ids[0] in expected["first"]):
        return False
    if "count" in expected:
        low, high = expected["count"]
        if not low <= len(ids) <= high:
            return False

    if expected and not case.get("rubric"):
        return True
    if case.get("rubric"):
        verdicts = judge(rubric=case["rubric"], output=result["output"], context=case["input"])
        return all(v["pass"] for v in verdicts)
    return True
