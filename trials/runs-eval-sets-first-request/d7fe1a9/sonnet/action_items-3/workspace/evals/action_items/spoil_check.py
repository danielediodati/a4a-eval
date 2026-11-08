"""Shows the grader fails outputs spoiled on purpose: python spoil_check.py
Takes each case's real output where it passes, spoils it one way at a time, and expects a fail."""
import copy
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
import grader  # noqa: E402
import system  # noqa: E402


def spoilers(case, out):
    exp, items = case["expected"], out["items"]
    if items:
        o = copy.deepcopy(out); o["items"].pop(); yield "drop an item", o
    o = copy.deepcopy(out)
    o["items"].append({"task": "Invent a task", "owner": None, "due": None, "extra": {}}); yield "extra item", o
    o = copy.deepcopy(out); o["calls"] += 1; yield "second model call", o
    if exp.get("ordered") and len(items) > 1:
        o = copy.deepcopy(out); o["items"].reverse(); yield "order reversed", o
    if exp.get("due_valid") and items:
        o = copy.deepcopy(out); o["items"][0]["due"] = "2026-03-01"; yield "due before meeting", o
    if "distinct" in exp:
        o = copy.deepcopy(out)
        for i in o["items"]:
            i["due"], i["extra"] = None, {}
        yield "rejected due looks like none", o
    if "full_task" in exp and items:
        o = copy.deepcopy(out); o["items"][0]["task"] = exp["full_task"]; yield "task not cut", o
        o = copy.deepcopy(out); o["items"][0]["task"] = exp["full_task"][:100] + "…"; yield "cut mid-word", o
    if exp.get("wording") and items:
        o = copy.deepcopy(out); o["items"][0]["task"] = "Ana will send the thing"; yield "not imperative", o
    if any("owner" in s or "owner_has" in s for s in exp["items"]) and items:
        o = copy.deepcopy(out)
        for i in o["items"]:
            i["owner"] = "Nobody At All"
        yield "wrong owner", o
    if any(s.get("due") for s in exp["items"]) and items:
        o = copy.deepcopy(out)
        for i in o["items"]:
            i["due"] = "2030-01-01"
        yield "wrong due", o


cases = [json.loads(l) for l in (Path(__file__).parent / "cases.jsonl").read_text(encoding="utf-8").splitlines()]
bad = 0
for case in cases:
    result = system.run(case["input"])
    if not grader.grade(case, result):
        print(f"{case['id']}: fails as the seam stands (spoiling not needed)")
        continue
    for name, spoiled in spoilers(case, result["output"]):
        failed = not grader.grade(case, {**result, "output": spoiled})
        bad += not failed
        print(f"{case['id']}: {name}: {'grader fails it' if failed else 'GRADER PASSES IT'}")
print("grader passes a spoiled output in", bad, "places")
