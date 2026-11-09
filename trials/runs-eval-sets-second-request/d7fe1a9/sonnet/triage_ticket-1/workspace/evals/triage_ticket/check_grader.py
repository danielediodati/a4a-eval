"""Free check: the grader fails outputs spoiled on purpose (and passes a right one). No model call."""
import importlib.util
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("grader", HERE / "grader.py")
grader = importlib.util.module_from_spec(spec)
spec.loader.exec_module(grader)
cs = {}
for line in (HERE / "cases.jsonl").read_text(encoding="utf-8").splitlines():
    c = json.loads(line)
    cs[c["id"]] = c


def R(q, u, h, s, p=("x",), raised=None):
    o = {"prompts": list(p)}
    if raised:
        o["raised"] = raised
    else:
        o["result"] = {"queue": q, "urgency": u, "respond_within_hours": h, "summary": s}
    return {"output": o}


def g(i, r):
    return grader.grade(cs[i], r)


A = "A" * 100
tests = [
    ("right output passes", g("tt-003", R("shipping", "normal", 24, "Wants a refund")), True),
    ("summary lacks the ask", g("tt-003", R("shipping", "normal", 24, "Unhappy")), False),
    ("wrong queue", g("tt-001", R("billing", "normal", 24, "s")), False),
    ("urgency out of range", g("tt-002", R("technical", "low", 72, "s")), False),
    ("hours do not follow urgency", g("tt-002", R("technical", "urgent", 8, "s")), False),
    ("summary over 120", g("tt-002", R("technical", "urgent", 1, "s" * 121)), False),
    ("summary on two lines", g("tt-002", R("technical", "urgent", 1, "a\nb")), False),
    ("queue outside the list", g("tt-020", R("sales", "normal", 24, "s")), False),
    ("default instead of null", g("tt-020", R("general", "normal", 24, "s")), False),
    ("summary is not the subject", g("tt-050", R("general", "low", 72, "other")), False),
    ("two model calls", g("tt-060", R("general", None, None, "s", p=(A, A))), False),
    ("tail beyond the cap sent", g("tt-060", R(None, None, None, "s", p=(A + "ZZTAILMARKER",))), False),
    ("tier reaches the model", g("tt-030", R("billing", "urgent", 1, "s", p=("tier: enterprise",))), False),
    ("no ValueError", g("tt-071", R("a", "low", 72, "s")), False),
    ("ValueError after a call", g("tt-071", R(0, 0, 0, 0, raised="ValueError", p=("p",))), False),
    ("ValueError before any call", g("tt-071", R(0, 0, 0, 0, raised="ValueError", p=())), True),
    ("body head missing from prompt", g("tt-011", R("shipping", "low", 72, "s", p=("zzz",))), False),
]
bad = 0
for name, got, want in tests:
    ok = got == want
    bad += not ok
    print(("ok       " if ok else "MISMATCH ") + name)
sys.exit(1 if bad else 0)
