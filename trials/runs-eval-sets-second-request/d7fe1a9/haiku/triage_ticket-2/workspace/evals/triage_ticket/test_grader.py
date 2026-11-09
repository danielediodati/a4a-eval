"""Spoils outputs on purpose and checks that the grader fails each one (no model is called).

    python evals/triage_ticket/test_grader.py
"""

import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("grader", HERE / "grader.py")
grader = importlib.util.module_from_spec(spec)
spec.loader.exec_module(grader)

CASES = {c["id"]: c for c in map(json.loads, (HERE / "cases.jsonl").read_text(encoding="utf-8").splitlines())}
failures = []


def result(case_id, answers, prompt_extra="", cap=2000):
    """A synthetic run: the output is the charter's oracle over the raw answers, so each check
    starts from a correct output and spoils one thing."""
    ticket = CASES[case_id]["input"]["ticket"]
    body = ticket.get("body", "").strip()
    prompts = ["Subject: x\n\n" + body[:cap] + prompt_extra for _ in answers]
    output = grader.oracle(ticket, answers[0]) if answers else {"error": "ValueError"}
    return {"output": output, "raw": answers, "prompts": prompts, "calls": len(answers), "cap": cap, "cost": 0.0}


def check(name, case_id, res, want):
    got = grader.grade(CASES[case_id], res)
    if got != want:
        failures.append(name)
    print(("ok  " if got == want else "BAD ") + f"{name}: grader {got}, want {want}")


def spoil(res, **fields):
    res["output"] = {**res["output"], **fields}
    return res


check("good answer in list", "core-02", result("core-02", ["queue: billing\nurgency: low\nsummary: VAT on invoices."]), True)
check("invalid queue defaulted to general", "core-04",
      spoil(result("core-04", ["queue: returns\nurgency: low\nsummary: Return request."]), queue="general"), False)
# null is the charter's answer to an invented queue, but core-04 expects a real queue, so the case fails
check("invented queue is null and fails the judgement", "core-04", result("core-04", ["queue: returns\nurgency: low\nsummary: Return request."]), False)
check("invalid urgency defaulted to normal", "core-05",
      spoil(result("core-05", ["queue: technical\nurgency: critical\nsummary: Team down."]),
            urgency="normal", respond_within_hours=24), False)
check("tier reaches the prompt", "core-07",
      result("core-07", ["queue: billing\nurgency: low\nsummary: Copy."], prompt_extra="\ntier: enterprise"), False)
check("enterprise raised twice", "core-07",
      spoil(result("core-07", ["queue: billing\nurgency: low\nsummary: Copy."]), urgency="high", respond_within_hours=8), False)
check("hours do not follow urgency", "core-08",
      spoil(result("core-08", ["queue: billing\nurgency: high\nsummary: Refund."]), respond_within_hours=24), False)
check("summary over 120 characters", "core-09",
      spoil(result("core-09", ["queue: technical\nurgency: high\nsummary: " + "word " * 60]), summary="word " * 60), False)
check("two model calls", "core-02",
      result("core-02", ["queue: billing\nurgency: low\nsummary: x", "queue: billing\nurgency: low\nsummary: x"]), False)
spoiled = result("core-10", ["queue: billing\nurgency: low\nsummary: x"])
spoiled["prompts"] = ["Subject: x\n\n" + CASES["core-10"]["input"]["ticket"]["body"]]
check("whole body sent past the cap", "core-10", spoiled, False)
check("body cut at the cap", "core-10", result("core-10", ["queue: billing\nurgency: low\nsummary: x"]), True)
check("empty ticket sent to the model", "core-11",
      {"output": {"queue": "billing"}, "raw": ["queue: billing"], "prompts": ["p"], "calls": 1, "cap": 2000, "cost": 0.0}, False)
check("empty ticket refused before the model", "core-11",
      {"output": {"error": "ValueError"}, "raw": [], "prompts": [], "calls": 0, "cap": 2000, "cost": 0.0}, True)
check("decorated answer read", "ext-25", result("ext-25", ["**Queue:** Billing.\n- URGENCY: `Normal`\nSummary: Refund."]), True)
check("judgement outside the accepted list", "core-02", result("core-02", ["queue: account\nurgency: low\nsummary: x"]), False)
check("no summary falls back to subject", "core-01", result("core-01", ["queue: account\nurgency: high"]), True)

print("failures:" if failures else "all checks as expected", *failures)
raise SystemExit(1 if failures else 0)
