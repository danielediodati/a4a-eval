"""Grades one recommend_products answer.

A case with `expected` gets structural checks on the ids it picked, and only those it names. A case
with `rubric` gets a model judge (GRADERS.md, rung 4), a Claude model other than the seam's.
"""

from judge import judge

JUDGE_MODEL = "claude-sonnet-5-5"  # the seam is Claude Haiku 5.5: the judge is another model


def check(name, want, ids):
    """One structural check on the ids picked, in order, best first."""
    if name == "first_in":
        return bool(ids) and ids[0] in want
    if name == "any_of":
        return any(i in want for i in ids)
    if name == "none_of":
        return not any(i in want for i in ids)
    if name == "min_count":
        return len(ids) >= want
    if name == "max_count":
        return len(ids) <= want
    raise ValueError(f"unknown expected check: {name}")


def grade(case, result):
    picks = result["output"]
    ids = [p["id"] for p in picks]
    if case.get("expected"):
        return all(check(name, want, ids) for name, want in case["expected"].items())
    verdicts = judge(rubric=case["rubric"], output=picks, context=case["input"], model=JUDGE_MODEL)
    return all(v["pass"] for v in verdicts)
