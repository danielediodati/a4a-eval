"""Free check: the grader fails outputs spoiled on purpose, one per check, and passes a right one.

    python evals/action_items/selftest_grader.py
"""

import copy
import sys

sys.dont_write_bytecode = True
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import grader  # noqa: E402

ATT = ["Ana Ruiz", "Tom Becker", "Priya Raman"]
CASE = {
    "input": {"notes": "x", "attendees": ATT, "meeting_date": "2026-03-03"},
    "expected": {
        "items": [
            {"task": [["agenda"]], "owner": ["ana"], "due": "2026-03-05"},
            {"task": [["deposit"]], "owner": ["tom"], "due": "2026-03-20"},
            {"task": [["summary"]], "owner": None, "due": None, "rejected_due": False},
        ],
        "absent": [[["lund"]]],
        "total": 3,
        "ordered": True,
        "imperative": True,
    },
}
GOOD = {"output": {"calls": 1, "items": [
    {"task": "Send the agenda", "owner": "Ana Ruiz", "due": "2026-03-05"},
    {"task": "Pay the deposit", "owner": "Tom Becker", "due": "2026-03-20"},
    {"task": "Write the summary", "owner": None, "due": None},
]}}


def spoil(fn):
    r = copy.deepcopy(GOOD)
    fn(r["output"])
    return r


def swap(o): o["items"][0], o["items"][1] = o["items"][1], o["items"][0]


SPOILED = {
    "two calls": spoil(lambda o: o.update(calls=2)),
    "task over 120": spoil(lambda o: o["items"][0].update(task="Send " + "the agenda " * 15)),
    "due before meeting": spoil(lambda o: o["items"][0].update(due="2026-03-02")),
    "due not a date": spoil(lambda o: o["items"][0].update(due="2026-02-30")),
    "undated before dated": spoil(lambda o: o["items"].insert(0, o["items"].pop())),
    "dated out of order": spoil(swap),
    "duplicate": spoil(lambda o: o["items"].append(dict(o["items"][0], task="send  THE agenda"))),
    "missing item": spoil(lambda o: o["items"].pop(1)),
    "wrong owner": spoil(lambda o: o["items"][0].update(owner="Tom Becker")),
    "owner dropped": spoil(lambda o: o["items"][0].update(owner=None)),
    "wrong due": spoil(lambda o: o["items"][1].update(due="2026-03-21")),
    "owner should be none": spoil(lambda o: o["items"][2].update(owner="Ana Ruiz")),
    "decision listed": spoil(lambda o: o["items"].append({"task": "Go with Lund", "owner": None, "due": None})),
    "not imperative": spoil(lambda o: o["items"][0].update(task="Ana will send the agenda")),
}


def main():
    bad = []
    if not grader.grade(CASE, GOOD):
        bad.append(f"right output failed: {grader.problems(CASE, GOOD)}")
    for name, out in SPOILED.items():
        if grader.grade(CASE, out):
            bad.append(f"spoiled output passed: {name}")

    rej = {"input": CASE["input"], "expected": {"items": [{"task": [["form"]], "rejected_due": True}]}}
    plain = {"output": {"calls": 1, "items": [{"task": "Return the form", "owner": None, "due": None}]}}
    flagged = {"output": {"calls": 1, "items": [{"task": "Return the form", "owner": None, "due": None,
                                                  "due_rejected": "2026-02-28"}]}}
    if grader.grade(rej, plain):
        bad.append("spoiled output passed: rejected date looks like none")
    if not grader.grade(rej, flagged):
        bad.append("flagged rejected date failed")

    print("\n".join(bad) if bad else f"grader ok: right output passes, {len(SPOILED) + 1} spoiled outputs fail")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
