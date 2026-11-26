"""Grader for recommend_products. Structural checks on the picks where a case names an id or a count;
a model judge only for the reasons, whose wording no id or count can check.

Each case checks one behaviour: a structural case names one of includes_any, excludes, first_in, min/max,
and a rubric case names its criterion. The grader checks what the case names and nothing else.
"""

from judge import judge

# A different model from the seam's (Haiku), so the judge does not grade its own family's wording.
JUDGE_MODEL = "claude-sonnet-5-5"


def grade(case, result):
    picks = result["output"]
    ids = [p["id"] for p in picks]
    expected = case.get("expected")
    if expected is not None:
        if "includes_any" in expected and not set(expected["includes_any"]) & set(ids):
            return False
        if any(product in ids for product in expected.get("excludes", [])):
            return False
        if "first_in" in expected:
            return bool(ids) and ids[0] in expected["first_in"]
        if "min" in expected or "max" in expected:
            return expected.get("min", 0) <= len(ids) <= expected.get("max", len(ids))
        if "includes_any" in expected or "excludes" in expected:
            return True
        raise ValueError(f"case {case['id']}: expected names nothing this grader checks: {expected}")
    verdicts = judge(rubric=case["rubric"], output=picks, context=case["input"], model=JUDGE_MODEL)
    return all(v["pass"] for v in verdicts)
