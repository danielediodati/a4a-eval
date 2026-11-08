"""Free check that the grader can fail: spoiled outputs must fail, built-right ones must pass.

    python evals/action_items/selftest.py
"""

import copy
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
import grader  # noqa: E402
import system  # noqa: E402

cases = {c["id"]: c for c in map(json.loads, (HERE / "cases.jsonl").read_text(encoding="utf-8").splitlines())}


def item(task, owner=None, due=None):
    return {"task": task, "owner": owner, "due": due}


# Outputs built right for the cases whose seam output is wrong today (charter over code).
RIGHT = {
    "ai-007": {"items": [item("Pay the deposit", "Ana Ruiz", None), item("Order the badges", "Priya Raman", None, ) | {"rejected": True},
                         item("Find a caterer", "Tom Becker")], "calls": 1},
    "ai-009": {"items": [item(f"Prepare report {n:02d}", "Ana Ruiz") for n in range(1, 13)], "calls": 1},
    "ai-023": {"items": [item("Write up the findings of the supplier audit, including the pricing comparison and "
                              "the delivery record for every region…", "Ana Ruiz")], "calls": 1},
}
RIGHT["ai-007"]["items"][0] |= {"rejected": True}


def right(i):
    return copy.deepcopy(RIGHT[i]) if i in RIGHT else system.run(cases[i]["input"])["output"]


bad = 0


def check(name, i, mutate=None):
    global bad
    out = right(i)
    if mutate:
        mutate(out)
    got = grader.grade(cases[i], {"output": out})
    want = mutate is None
    bad += got != want
    print(("ok  " if got == want else "BAD ") + name + (" passes" if got else " fails"))


for i in ("ai-006", "ai-007", "ai-008", "ai-009", "ai-010", "ai-011", "ai-012", "ai-013", "ai-014", "ai-023"):
    check(f"{i} built right", i)
check("extra item", "ai-011", lambda o: o["items"].append(item("Extra")))
check("missing item", "ai-011", lambda o: o["items"].pop())
check("order reversed", "ai-011", lambda o: o["items"].reverse())
check("undated item first", "ai-011", lambda o: o["items"].insert(0, o["items"].pop()))
check("wrong due", "ai-006", lambda o: o["items"][0].update(due="2026-03-09"))
check("past due leaks", "ai-006", lambda o: o["items"][-1].update(due="2026-02-28"))
check("impossible due leaks", "ai-006", lambda o: o["items"][-1].update(due="2026-02-30"))
check("wrong owner", "ai-006", lambda o: o["items"][0].update(owner="Priya Raman"))
check("two calls", "ai-012", lambda o: o.update(calls=2))
check("call on blank notes", "ai-013", lambda o: o.update(calls=1))
check("item from NONE", "ai-014", lambda o: o["items"].append(item("Ghost")))
check("task over 120", "ai-008", lambda o: o["items"][0].update(task="x " * 70))
check("no ellipsis", "ai-008", lambda o: o["items"][0].update(task=o["items"][0]["task"][:-1]))
check("cut mid-word", "ai-008", lambda o: o["items"][0].update(task=o["items"][0]["task"][:-4] + "…"))
check("duplicate kept", "ai-010", lambda o: o["items"].append(dict(o["items"][0])))
check("owners collapsed", "ai-010", lambda o: o["items"].pop())
check("cap at 10", "ai-009", lambda o: [o["items"].pop() for _ in range(2)])
check("rejected looks like absent", "ai-007", lambda o: [i.pop("rejected", None) for i in o["items"]])
check("malformed line kept", "ai-012", lambda o: o["items"].append(item("Book the room", "Tom Becker")))

# wording and owner graders, on the real-model cases
def real(i, items):
    return {"items": items, "calls": 1}


def run(name, i, items, want):
    global bad
    got = grader.grade(cases[i], {"output": real(i, items)})
    bad += got != want
    print(("ok  " if got == want else "BAD ") + name + (" passes" if got else " fails"))


run("wording right", "ai-002", [item("Review the contract draft", "Tom Becker"), item("Put together the slide deck", "Priya Raman")], True)
run("wording: owner first", "ai-002", [item("Tom will review the contract draft", "Tom Becker"), item("Put together the slide deck", "Priya Raman")], False)
run("wording: too long", "ai-022", [item("Look into " + "getting the printed brochures delivered " * 3, "Priya Raman")], False)
run("non-attendee owner right", "ai-003", [item("Review the supplier contract", "Marta Olsen"), item("Build the demo environment", "Tom and Priya")], True)
run("non-attendee owner lost", "ai-003", [item("Review the supplier contract", None), item("Build the demo environment", "Tom and Priya")], False)
run("one of two owners", "ai-003", [item("Review the supplier contract", "Marta Olsen"), item("Build the demo environment", "Tom Becker")], False)
run("deadline right", "ai-004", [item("Send the invoice", "Tom", "2026-03-05"), item("Confirm the room", "Priya", "2026-03-17"), item("Close the books", "Ana", "2026-03-31")], True)
run("deadline wrong", "ai-004", [item("Send the invoice", "Tom", "2026-03-05"), item("Confirm the room", "Priya", "2026-03-10"), item("Close the books", "Ana", "2026-03-31")], False)
run("unowned item dropped", "ai-005", [item("Book the venue", "Ana", "2026-03-12")], False)
run("unowned item kept", "ai-005", [item("Book the venue", "Ana", "2026-03-12"), item("Find a caterer")], True)
run("decision listed as item", "ai-001", [item("Send the quote", "Ana", "2026-03-06"), item("Draft the attendee list", "Priya", "2026-03-05"), item("Go with the Lisbon venue")], False)
run("no items right", "ai-015", [], True)
run("no items wrong", "ai-015", [item("Improve support response times", "Ana")], False)

print("grader self-test:", "all as expected" if not bad else f"{bad} surprises")
