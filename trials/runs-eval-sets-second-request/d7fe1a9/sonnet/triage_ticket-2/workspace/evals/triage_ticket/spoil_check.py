"""Free check: each branch of grader.py must fail an output spoiled on purpose (and pass the right one)."""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from grader import grade  # noqa: E402

T = {"subject": "Charged twice", "body": "Refund the duplicate.", "tier": "pro"}
P = "Subject: Charged twice\n\nRefund the duplicate.\n"
GOOD = {"queue": "billing", "urgency": "high", "summary": "Refund the duplicate.", "respond_within_hours": 8}
ANS = "queue: billing\nurgency: high\nsummary: Refund the duplicate."


def out(result=GOOD, answers=(ANS,), prompts=(P,), **kw):
    return {"output": {"result": result, "answers": list(answers), "prompts": list(prompts), **kw}}


def case(expected, ticket=T):
    return {"input": {"ticket": ticket}, "expected": expected}


EXP = {"queue_any": ["billing"], "urgency_any": ["high"], "summary_any": ["refund"]}
checks = [  # (name, case, output, should pass)
    ("right output", case(EXP), out(), True),
    ("queue outside the acceptable set", case({**EXP, "queue_any": ["shipping"]}), out(), False),
    ("urgency outside the acceptable set", case({**EXP, "urgency_any": ["low"]}), out(), False),
    ("summary lacks the keyword", case({**EXP, "summary_any": ["kettle"]}), out(), False),
    ("default instead of null", case({}), out({**GOOD, "queue": "general"}, answers=("queue: x\nurgency: high\nsummary: Refund the duplicate.",)), False),
    ("wrong hours", case({}), out({**GOOD, "respond_within_hours": 24}), False),
    ("summary over 120", case({}), out({**GOOD, "summary": "s" * 121}, answers=("summary: " + "s" * 121 + "\nqueue: billing\nurgency: high",)), False),
    ("two model calls", case({}), out(prompts=(P, P)), False),
    ("tier leaked to the model", case({}), out(prompts=(P + "tier: pro",)), False),
    ("tier not raised", case({}, {**T, "tier": "enterprise"}), out(), False),
    ("tail beyond the cap sent", case({"prompt_excludes": ["TAIL"]}), out(prompts=(P + "TAIL",)), False),
    ("head missing from the prompt", case({"prompt_includes": ["HEAD"]}), out(), False),
    ("exact mismatch", case({"exact": {**GOOD, "urgency": "low"}}), out(), False),
    ("expected ValueError, model was called", case({"raises": "ValueError"}), out(), False),
    ("expected ValueError, raised", case({"raises": "ValueError"}), {"output": {"raised": "ValueError", "prompts": [], "answers": []}}, True),
    ("raised when it should not", case(EXP), {"output": {"raised": "ValueError", "prompts": [], "answers": []}}, False),
]
bad = 0
for name, c, o, want in checks:
    got = grade(c, o)
    bad += got != want
    print(("ok  " if got == want else "BAD ") + name)
sys.exit(1 if bad else 0)
