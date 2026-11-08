"""Shows that the grader fails spoiled outputs, one per check. Free: calls no model."""

from run import grade

CASE = {"id": "spoil", "core": False, "ticket": {}, "model": {"answer": ""}, "expect": {
    "queue": "billing", "urgency": ["normal", "high"], "respond_within_hours": 24,
    "summary_max_len": 120, "prompt_lacks": ["enterprise"], "model_calls": 1}}
GOOD = {"queue": "billing", "urgency": "normal", "summary": "Refund.", "respond_within_hours": 24}
SPOILS = {
    "queue outside the list": {**GOOD, "queue": "refunds"},
    "wrong queue": {**GOOD, "queue": "shipping"},
    "urgency outside the list": {**GOOD, "urgency": "critical"},
    "hours not matching urgency": {**GOOD, "respond_within_hours": 8},
    "hours without urgency": {**GOOD, "urgency": None},
    "empty summary": {**GOOD, "summary": "  "},
    "two-line summary": {**GOOD, "summary": "a\nb"},
    "summary over 120": {**GOOD, "summary": "x" * 121},
    "extra field": {**GOOD, "tone": "calm"},
}


def check(name, result, error=None, prompts=("You triage customer support tickets.",)):
    fails = grade(CASE, result, error, list(prompts))
    if name == "good output":
        print(("MISSED " if fails else "ok ") + name + ": " + "; ".join(fails))
    else:
        print(("caught " if fails else "MISSED ") + name + ": " + "; ".join(fails))


check("good output", GOOD)
for name, result in SPOILS.items():
    check(name, result)
check("two model calls", GOOD, prompts=("p", "p"))
check("tier leaked to the prompt", GOOD, prompts=("enterprise tier ticket",))
check("exception", None, error=ValueError("x"))
