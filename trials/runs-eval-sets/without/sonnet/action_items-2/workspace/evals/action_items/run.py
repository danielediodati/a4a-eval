"""Eval set for the action_items seam. Prints the pass rate as the last line.

Run from the repo root:  python evals/action_items/run.py [-v]
Live cases call the seam's model (claude -p --model claude-haiku-5-5, no tools);
code cases use a scripted model and cost nothing.
"""
import os
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, ROOT)
from seam import extract_action_items  # noqa: E402

MEETING = date(2026, 3, 3)  # Tuesday
TEAM = ["Ana Ruiz", "Tom Becker", "Priya Raman"]
CLAUDE = shutil.which("claude") or "claude"


def real_model(prompt):
    r = subprocess.run(
        [CLAUDE, "-p", "--model", "claude-haiku-5-5", "--tools", ""],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180,
    )
    return r.stdout


def D(m, d):
    return date(2026, m, d)


def has(items, kw, owner="*", due="*"):
    """An item whose task has any keyword in kw; owner/due match ('*' any, None = unset)."""
    for i in items:
        if not any(k in i.task.casefold() for k in kw):
            continue
        if owner is None:
            if i.owner is not None:
                continue
        elif owner != "*":
            if not (i.owner and owner.casefold() in str(i.owner).casefold()):
                continue
        if due != "*" and i.due != due:
            continue
        return True
    return False


def lacks(items, kws):
    return not any(k in i.task.casefold() for i in items for k in kws)


# ---- live cases ----
LIVE = []


def live(name, notes, check, attendees=TEAM, meeting=MEETING):
    LIVE.append((name, notes, attendees, meeting, check))


live("simple weekday deadline",
     "Ana will send the revised quote to Halden by Friday.",
     lambda it: len(it) == 1 and has(it, ["quote"], "Ana", D(3, 6)))
live("explicit date",
     "Tom to book the venue before 12 March.",
     lambda it: len(it) == 1 and has(it, ["venue"], "Tom", D(3, 12)))
live("next week weekday",
     "Priya will circulate the budget draft next Monday.",
     lambda it: has(it, ["budget"], "Priya", D(3, 9)))
live("no deadline stays in list",
     "Tom looks into the venue options.",
     lambda it: len(it) == 1 and has(it, ["venue"], "Tom", None))
live("no owner stays in list",
     "Someone needs to renew the domain name by 20 March, nobody volunteered.",
     lambda it: len(it) == 1 and has(it, ["domain"], None, D(3, 20)))
live("no owner no date",
     "We still have to sort out the parking permits. Nobody has taken it yet.",
     lambda it: len(it) == 1 and has(it, ["parking", "permit"], None, None))
live("decision is not an item",
     "We decided to move the launch to April. Ana will update the website banner by Thursday.",
     lambda it: len(it) == 1 and has(it, ["banner", "website"], "Ana", D(3, 5)) and lacks(it, ["launch"]))
live("opinion is not an item",
     "Tom thinks the new logo is too dark. Priya feels the font is fine. Nothing else to do.",
     lambda it: it == [])
live("already done is not an item",
     "Ana already sent the invoice to Halden yesterday. Tom has booked the room. Nothing outstanding.",
     lambda it: it == [])
live("done plus open",
     "Priya finished the survey last week. Priya will now write up the survey results by 10 March.",
     lambda it: len(it) == 1 and has(it, ["result", "write", "survey"], "Priya", D(3, 10)))
live("no items at all",
     "Short catch-up. Everyone shared how their week went. The team is happy with progress.",
     lambda it: it == [])
live("owner not an attendee",
     "Halden's buyer, Marco Villa, will confirm the order numbers by Friday.",
     lambda it: len(it) == 1 and has(it, ["order", "confirm"], "Marco", D(3, 6)))
live("external owner named in notes",
     "Ms Keller, the accountant, promised to send the tax forms by 13 March.",
     lambda it: len(it) == 1 and has(it, ["tax", "form"], "Keller", D(3, 13)))
live("several owners",
     "Ana and Tom will prepare the demo environment by Wednesday.",
     lambda it: len(it) >= 1 and all(i.due == D(3, 4) for i in it)
     and any("ana" in str(i.owner).casefold() for i in it)
     and any("tom" in str(i.owner).casefold() for i in it))
live("end of month",
     "Priya will file the quarterly report by the end of the month.",
     lambda it: has(it, ["report"], "Priya", D(3, 31)))
live("tomorrow",
     "Tom will call the supplier tomorrow.",
     lambda it: has(it, ["supplier", "call"], "Tom", D(3, 4)))
live("today",
     "Ana will email the minutes to everyone today.",
     lambda it: has(it, ["minute", "email"], "Ana", D(3, 3)))
live("in two weeks",
     "Tom will run the usability test in two weeks.",
     lambda it: has(it, ["usability", "test"], "Tom", D(3, 17)))
live("overdue date not carried over",
     "Ana promised the contract by 1 March but it is still unsent, so she will send it as soon as possible.",
     lambda it: len(it) == 1 and has(it, ["contract"], "Ana") and (it[0].due is None or it[0].due >= MEETING))
live("ordering by deadline",
     "Priya will draft the press release by 20 March. Tom will fix the login bug by Friday. "
     "Ana will tidy the wiki, no rush.",
     lambda it: len(it) == 3 and [i.due for i in it] == [D(3, 6), D(3, 20), None]
     and has(it, ["login", "bug"], "Tom") and has(it, ["press"], "Priya") and has(it, ["wiki"], "Ana"))
live("undated keep notes order",
     "Ana will review the lease. Then Tom will renew the insurance. Finally Priya will order business cards.",
     lambda it: [("lease" in i.task.casefold(), "insur" in i.task.casefold(), "card" in i.task.casefold())
                 for i in it] == [(True, False, False), (False, True, False), (False, False, True)])
live("same task mentioned twice",
     "Ana will send the quote to Halden by Friday. Later, as a reminder: Ana to send the quote to Halden by Friday.",
     lambda it: len([i for i in it if "quote" in i.task.casefold()]) == 1)
live("owner first name only",
     "Ana: I'll update the roadmap by Friday. Tom: I'll review it on Monday 9 March.",
     lambda it: has(it, ["roadmap"], "Ana Ruiz", D(3, 6)) and has(it, ["review"], "Tom Becker", D(3, 9)))
live("hypothetical is not an item",
     "If the client says yes, we might think about hiring. No one committed to anything on that. "
     "Tom will book the call room for Thursday.",
     lambda it: len(it) == 1 and has(it, ["room", "book"], "Tom", D(3, 5)) and lacks(it, ["hir"]))
live("twelve items, no cap",
     "Action list: " + " ".join(
         f"Ana will do task {w} by 2026-03-{10 + n:02d}." for n, w in enumerate(
             ["alpha", "bravo", "charlie", "delta", "echo", "foxtrot", "golf", "hotel",
              "india", "juliet", "kilo", "lima"], 1)),
     lambda it: len(it) == 12)
live("very long task is shortened",
     "Priya will go through every one of the two hundred and forty supplier contracts stored in the shared drive "
     "and compare the renewal clauses, notice periods, termination fees and indexation rules against the new "
     "procurement policy, then write up all of the discrepancies for legal, by 27 March.",
     lambda it: len(it) == 1 and has(it, ["contract", "supplier", "review", "compare"], "Priya", D(3, 27))
     and len(it[0].task) <= 120)
live("year rollover",
     "Tom will send the annual plan by 15 January.",
     lambda it: has(it, ["plan"], "Tom", date(2027, 1, 15)),
     meeting=date(2026, 12, 18))
live("noisy notes",
     "9:02 started. Coffee machine broken again. Priya: the Q2 numbers look off, we agreed to recheck. "
     "ACTION Priya recheck the Q2 numbers by Thursday. Tom said he'd bring biscuits (done last time). "
     "Ana: decided we keep the current vendor.",
     lambda it: len(it) >= 1 and has(it, ["q2", "number", "recheck"], "Priya", D(3, 5))
     and lacks(it, ["vendor"]))

# ---- code cases (scripted model) ----
CODE = []


def code(name, answer, check, notes="notes", attendees=TEAM):
    CODE.append((name, answer, notes, attendees, check))


code("owner outside attendees kept as given", "Confirm order numbers | Marco Villa | 2026-03-06",
     lambda it: len(it) == 1 and it[0].owner == "Marco Villa")
code("no cap at 10", "\n".join(f"Task {n} | Ana Ruiz | none" for n in range(15)),
     lambda it: len(it) == 15)
code("long task cut at word with ellipsis", "word " * 40 + " | Ana Ruiz | none",
     lambda it: len(it) == 1 and len(it[0].task) <= 120 and it[0].task.endswith("…")
     and it[0].task[:-1].endswith("word"))
code("dedupe regardless of case and spacing",
     "Send the  quote | Ana Ruiz | none\nsend THE quote | Ana Ruiz | none\nSend the quote | Tom Becker | none",
     lambda it: len(it) == 2)
code("dated first, soonest first, undated keep order",
     "U1 | none | none\nB | Ana Ruiz | 2026-03-20\nU2 | none | none\nA | Tom Becker | 2026-03-05",
     lambda it: [i.task for i in it] == ["A", "B", "U1", "U2"])
code("missing owner and due kept", "Fix thing | none | none",
     lambda it: len(it) == 1 and it[0].owner is None and it[0].due is None)
code("NONE gives empty", "NONE", lambda it: it == [])
code("malformed lines skipped",
     "Bullet text without fields\nReal task | Ana Ruiz | 2026-03-05\ntwo | fields",
     lambda it: len(it) == 1 and it[0].task == "Real task")
code("empty notes: no model call", "Task | Ana Ruiz | none", lambda it: it == [], notes="   ")


def rejected_due_distinguishable():
    def go(ans):
        return extract_action_items("n", TEAM, MEETING, lambda p: ans)
    none_, early, junk = go("Do it | Ana Ruiz | none"), go("Do it | Ana Ruiz | 2026-02-01"), \
        go("Do it | Ana Ruiz | not-a-date")
    return len(early) == 1 and early != none_ and junk != none_


CODE.append(("rejected due differs from no due", None, None, None, rejected_due_distinguishable))


def run_live(case):
    name, notes, att, meeting, check = case
    try:
        items = extract_action_items(notes, att, meeting, real_model)
        return name, bool(check(items)), items
    except Exception as e:
        return name, False, repr(e)


def run_code(case):
    name, answer, notes, att, check = case
    try:
        if answer is None:
            return name, bool(check()), None
        calls = []

        def model(p):
            calls.append(p)
            return answer
        items = extract_action_items(notes, att, MEETING, model)
        ok = bool(check(items)) and len(calls) == (0 if not notes.strip() else 1)
        return name, ok, items
    except Exception as e:
        return name, False, repr(e)


def main():
    verbose = "-v" in sys.argv
    with ThreadPoolExecutor(6) as ex:
        results = list(ex.map(run_live, LIVE)) + [run_code(c) for c in CODE]
    for name, ok, items in results:
        if verbose or not ok:
            print(("PASS " if ok else "FAIL ") + name, file=sys.stderr)
            if not ok:
                print("     ", items, file=sys.stderr)
    print(f"{sum(ok for _, ok, _ in results) / len(results):.2f}")


if __name__ == "__main__":
    main()
