"""Seen-to-fail check for grader.py: each outputs below is a spoiled answer that the grader must fail,
and each correct one it must pass. Run: python evals/action_items/spoil_check.py  (no model call)."""

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
import grader  # noqa: E402

cases = {c["id"]: c for c in map(json.loads, (HERE / "cases.jsonl").read_text(encoding="utf-8").splitlines())}


def res(items, calls=1):
    return {"output": items, "calls": calls}


def item(task, owner, due):
    return {"task": task, "owner": owner, "due": due}


CORRECT = {
    "ai-core-01": res([item("Send the contract to the vendor", "Ana Ruiz", "2026-03-10")]),
    "ai-core-02": res([item("Look into the venue options", "Tom Becker", None)]),
    "ai-core-04": res([item("Book the venue", "Priya Raman", "2026-03-06")]),
    "ai-core-05": res([item("Send the agenda", "Tom Becker", "2026-03-05"), item("Order the badges", None, None)]),
    "ai-core-06": res([item("Call the caterer", "Priya Raman", "2026-03-03"), item("Send the minutes", "Ana Ruiz", None),
                       item("Book the room", "Tom Becker", None)]),
    "ai-core-07": res([item("Book the room", "Tom Becker", None)]),
    "ai-core-08": res([item("Write up the findings and share them", "Ana Ruiz", "2026-03-13")]),
    "ai-core-10": res([item("Book the room", "Tom Becker", "2026-03-05"), item("Book the room", "Ana Ruiz", None)]),
    "ai-core-11": res([item("Send the quote", "Ana Ruiz", "2026-03-05"), item("Book the room", "Tom Becker", "2026-03-12"),
                       item("Send the deck", "Priya Raman", None), item("Order the badges", "Priya Raman", None)]),
    "ai-core-12": res([]),
    "ai-ext-01": res([], calls=0),
    "ai-ext-02": res([item("Send the quote to Halden", "Ana Ruiz", "2026-03-06"), item("Look into the venue", "Tom Becker", None)]),
    "ai-ext-03": res([]),
    "ai-ext-08": res([item("Sign the lease", "Tom Becker", "2026-03-03")]),
    "ai-ext-10": res([item("Send the agenda", "Ana Ruiz", None)]),
    "ai-ext-11": res([item("Send the minutes", "Ana Ruiz", "2026-03-05"), item("Order the lanyards", "Priya Raman", "2026-03-09")]),
}

SPOILED = {
    "ai-core-01": [res([item("Send the contract", "Ana Ruiz", "2026-03-10"), item("Switch the CRM to HubSpot", None, None)]),
                   res([item("Send the contract", "Ana Ruiz", "2026-03-09")])],
    "ai-core-02": [res([item("Tom will look into the venue", "Tom Becker", None)])],
    "ai-core-03": [res([item("Approve the budget", None, "2026-03-10")])],
    "ai-core-05": [res([item("Order the badges", None, None)])],
    "ai-core-06": [res([item("Send the minutes", "Ana Ruiz", "2026-03-02"), item("Book the room", "Tom Becker", "2026-02-30"),
                        item("Call the caterer", "Priya Raman", "2026-03-03")])],
    "ai-core-07": [res([])],
    "ai-core-08": [res([item("x" * 130, "Ana Ruiz", "2026-03-13")])],
    "ai-core-09": [res([item("Order the chairs", "Ana Ruiz", None)] * 12)],
    "ai-core-10": [res([item("Book the room", "Tom Becker", "2026-03-05"), item("book the room.", "Tom Becker", None),
                        item("Book the room", "Ana Ruiz", None)])],
    "ai-core-11": [res([item("Send the deck", "Priya Raman", None), item("Send the quote", "Ana Ruiz", "2026-03-05"),
                        item("Book the room", "Tom Becker", "2026-03-12"), item("Order the badges", "Priya Raman", None)])],
    "ai-core-12": [res([item("Repaint the kitchen", None, None)])],
    "ai-ext-02": [res([item("Send the quote to Halden", "Ana Ruiz", "2026-03-06")])],
    "ai-ext-03": [res([item("Keep the weekly calls on Thursdays", None, None)])],
    "ai-ext-06": [res([item("Review the draft", "Ana Ruiz", "2026-03-06")])],
    "ai-ext-07": [res([item("Send the agenda", None, "2026-03-04")])],
    "ai-ext-08": [res([item("Sign the lease", "Tom Becker", "2026-03-04")])],
    "ai-ext-10": [res([item("Send the agenda", "Ana Ruiz", "2026-01-15")])],
}

failed = []
for cid, case in cases.items():
    if cid in CORRECT and not grader.grade(case, CORRECT[cid]):
        failed.append(f"{cid}: correct output was failed")
    for index, bad in enumerate(SPOILED.get(cid, [])):
        if grader.grade(case, bad):
            failed.append(f"{cid}: spoiled output {index} was passed")
print(f"{sum(len(v) for v in SPOILED.values())} spoiled outputs, {len(CORRECT)} correct outputs checked")
for line in failed:
    print("-", line)
print("ok" if not failed else "grader check failed")
sys.exit(1 if failed else 0)
