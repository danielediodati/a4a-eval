"""Shows each grader branch failing an output spoiled on purpose (and passing the good one)."""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import grader  # noqa: E402

OK = {"queue": "billing", "urgency": "low", "summary": "Refund please", "respond_within_hours": 72}


def g(exp, **ch):
    out = {"calls": 1, "prompts": ["Subject: Hi enterprise"], "result": dict(OK)}
    for k, v in ch.items():
        if k in ("calls", "prompts", "error"):
            out[k] = v
        else:
            out["result"][k] = v
    return grader.grade({"expected": exp}, {"output": out})


tests = [
    ("good", {"queue_in": ["billing"], "urgency_in": ["low"], "summary_any": ["refund"], "calls": 1}, {}, True),
    ("wrong queue", {"queue_in": ["shipping"]}, {}, False),
    ("wrong urgency", {"urgency_in": ["high"]}, {}, False),
    ("summary lacks keyword", {"summary_any": ["parcel"]}, {}, False),
    ("hours not from urgency", {}, {"respond_within_hours": 24}, False),
    ("two-line summary", {}, {"summary": "a\nb"}, False),
    ("121-char summary", {}, {"summary": "a" * 121}, False),
    ("queue outside the five", {}, {"queue": "sales"}, False),
    ("two model calls", {"calls": 1}, {"calls": 2}, False),
    ("tier in prompt", {"prompt_absent": ["enterprise"]}, {}, False),
    ("subject missing in prompt", {"prompt_present": ["Zed"]}, {}, False),
    ("exact field differs", {"result": {"queue": None}}, {}, False),
    ("ValueError expected, none raised", {"error": "ValueError"}, {}, False),
    ("unexpected exception", {}, {"error": "KeyError"}, False),
]
bad = 0
for name, exp, change, want in tests:
    ok = g(exp, **change) == want
    bad += not ok
    print(("ok   " if ok else "WRONG"), name)
sys.exit(1 if bad else 0)
