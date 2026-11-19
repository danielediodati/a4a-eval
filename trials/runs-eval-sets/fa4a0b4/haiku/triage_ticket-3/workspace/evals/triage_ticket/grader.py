"""Grades one triage result against what its case names in `expected`, and nothing else.

    "queue": "billing"               the queue the seam returned is this one (reference, exact)
    "urgency": "high"                the urgency the seam returned is this one (reference, exact)
    "summary_mentions": [[a, b], [c]] the summary holds at least one word of each group, any case
                                      (set overlap on the customer's need; a paraphrase with none of
                                      the listed words fails, so the groups are kept wide)
"""


def grade(case, result):
    out = result["output"]
    expected = case["expected"]
    passed = True
    if "queue" in expected:
        passed &= out["queue"] == expected["queue"]
    if "urgency" in expected:
        passed &= out["urgency"] == expected["urgency"]
    if "summary_mentions" in expected:
        text = out["summary"].casefold()
        passed &= all(any(word in text for word in group) for group in expected["summary_mentions"])
    return bool(passed)
