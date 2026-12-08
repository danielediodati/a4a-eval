"""Eval set for the action_items seam. Prints the pass share (0-1) alone on the last line.

Run from the repo root:  python evals/action_items/run_eval.py
Live cases call Claude Haiku 5.5 once each; "code" cases use a canned model (no cost).
"""
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import date

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))
from seam import extract_action_items  # noqa: E402

TEAM = ["Ana Ruiz", "Tom Becker", "Priya Raman"]
M = date(2026, 3, 3)  # Tuesday
D = date


def haiku(prompt):
    r = subprocess.run(
        ["claude", "-p", "--model", "claude-haiku-5-5", "--tools", ""],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180,
    )
    if r.returncode != 0:
        raise RuntimeError(r.stderr.strip() or "claude failed")
    return r.stdout


def owner_has(item, name):
    return item.owner is not None and name.lower() in item.owner.lower()


def find(items, *words):
    return [i for i in items if any(w.lower() in i.task.lower() for w in words)]


# Each check returns None on pass or a failure string.
def one(items, words, owner, due):
    got = find(items, *words)
    if len(got) != 1:
        return f"expected exactly 1 item matching {words}, got {len(got)}: {items}"
    i = got[0]
    if owner is None:
        if i.owner is not None:
            return f"owner should be None, got {i.owner}"
    elif not owner_has(i, owner):
        return f"owner should contain {owner!r}, got {i.owner!r}"
    if i.due != due:
        return f"due should be {due}, got {i.due}"
    return None


def count(items, n):
    return None if len(items) == n else f"expected {n} items, got {len(items)}: {items}"


def all_of(*fs):
    def f(items):
        for g in fs:
            r = g(items)
            if r:
                return r
    return f


def mk(name, notes, check, meeting=M, attendees=TEAM):
    return dict(name=name, notes=notes, check=check, meeting=meeting, attendees=attendees)


def check_order(items):
    dated = [i for i in items if i.due]
    if len(items) != 4 or len(dated) != 3:
        return f"expected 4 items, 3 dated, got {items}"
    if [i.due for i in items[:3]] != sorted(i.due for i in dated) or items[3].due:
        return f"bad order: {items}"


def check_both(items):
    if not items or len(items) > 2:
        return f"expected 1-2 items: {items}"
    if not (any(owner_has(i, "Ana") for i in items) and any(owner_has(i, "Tom") for i in items)):
        return f"both Ana and Tom should be owners: {items}"
    if any(i.due != D(2026, 3, 5) for i in items):
        return f"due should be 2026-03-05: {items}"


def check_short(items):
    if not items:
        return "no items"
    return None if all(len(i.task) <= 120 for i in items) else "task over 120 chars"


def check_cap(items):
    return None if len(items) == 12 else f"expected all 12 items, got {len(items)}"


LIVE = [
    mk("simple_dated", "Ana will send the revised quote to Halden by Friday.",
       lambda it: one(it, ["quote"], "Ana", D(2026, 3, 6))),
    mk("no_due", "Tom said he'd look into the venue options for the offsite.",
       lambda it: one(it, ["venue"], "Tom", None)),
    mk("no_owner_kept", "We need the meeting room booked for the workshop, but nobody volunteered to do it.",
       lambda it: one(it, ["room", "book"], None, None)),
    mk("decision_only", "We decided to go with vendor B. Everyone agreed the budget is fine. Meeting closed.",
       lambda it: count(it, 0)),
    mk("already_done_excluded",
       "Priya already sent the invoice to the client yesterday. Tom will update the pricing sheet by Thursday.",
       all_of(lambda i: count(i, 1), lambda i: one(i, ["pricing"], "Tom", D(2026, 3, 5)))),
    mk("opinion_excluded",
       "Tom thinks the website could use a redesign at some point. Nobody is taking that on right now.",
       lambda it: count(it, 0)),
    mk("outside_owner_kept",
       "Marta from legal will review the supplier contract by March 10. Ana is not involved.",
       lambda it: one(it, ["contract"], "Marta", D(2026, 3, 10))),
    mk("two_owners", "Ana and Tom will prepare the demo for the board by Thursday.", check_both),
    mk("ordering",
       "Tom to file the expense report by March 20. Ana to book the flights, no date set. "
       "Priya will draft the press release by March 6. Ana to sign the NDA by March 12.",
       check_order),
    mk("relative_tomorrow", "Priya will email the agenda to everyone tomorrow.",
       lambda it: one(it, ["agenda"], "Priya", D(2026, 3, 4))),
    mk("relative_two_weeks", "Tom will deliver the prototype in two weeks.",
       lambda it: one(it, ["prototype"], "Tom", D(2026, 3, 17))),
    mk("end_of_month", "Ana will close the Q1 budget review by the end of the month.",
       lambda it: one(it, ["budget"], "Ana", D(2026, 3, 31))),
    mk("next_monday", "Priya will share the survey results next Monday.",
       lambda it: one(it, ["survey"], "Priya", D(2026, 3, 9))),
    mk("same_day", "Tom will fix the login bug today before he leaves.",
       lambda it: one(it, ["login", "bug"], "Tom", D(2026, 3, 3))),
    mk("month_day_format", "Ana will submit the grant application by March 12th.",
       lambda it: one(it, ["grant"], "Ana", D(2026, 3, 12))),
    mk("year_rollover", "Tom will send the annual report to the auditors by January 8.",
       lambda it: one(it, ["report"], "Tom", D(2027, 1, 8)), meeting=D(2026, 12, 18)),
    mk("duplicate_mention",
       "Ana will send the quote to Halden. Later on: reminder, Ana to send the quote to Halden, "
       "as agreed earlier.",
       lambda it: count(it, 1)),
    mk("reassigned",
       "Priya won't be doing the audit after all; Tom will take it over and finish by Friday.",
       lambda it: one(it, ["audit"], "Tom", D(2026, 3, 6))),
    mk("first_name_maps_to_attendee",
       "Priya takes the action to renew the domain, due March 15.",
       lambda it: one(it, ["domain"], "Priya Raman", D(2026, 3, 15))),
    mk("italian_notes", "Tom manderà il verbale a tutti entro venerdì. Abbiamo deciso di rimandare il lancio.",
       lambda it: one(it, ["verbale", "minutes", "send", "invia"], "Tom", D(2026, 3, 6))),
    mk("noise_one_action",
       "Long chat about the weather and the new coffee machine. We agreed the roadmap is fine as is. "
       "Priya was thanked for last month's work. Ana will order more badges by March 9. "
       "Everyone liked the new logo.",
       all_of(lambda i: count(i, 1), lambda i: one(i, ["badge"], "Ana", D(2026, 3, 9)))),
    mk("long_task_cut",
       "Tom will compile a comprehensive written summary of every customer complaint received across all "
       "regional offices during the last three quarters, cross-reference each one with the relevant "
       "support ticket and the responsible account manager, and circulate it to the leadership team "
       "by March 27.",
       check_short),
    mk("no_cap_twelve_items",
       "Actions: Ana to order laptops; Ana to renew the license; Tom to patch the server; Tom to write the "
       "runbook; Priya to book the venue; Priya to hire a caterer; Ana to update the website; "
       "Tom to review the pull requests; Priya to print the posters; Ana to call the bank; "
       "Tom to test the backups; Priya to send the newsletter.",
       check_cap),
    mk("none_when_chatter", "Quick sync. Nothing to report, all on track.", lambda it: count(it, 0)),
]


# --- code cases: canned model answer, checks the charter's fixed rules -------------
def code(name, answer, check):
    return dict(name=name, answer=answer, check=check, notes="n")


LONG = "Compile the " + "very detailed " * 12 + "report for leadership"


def c_cut(items):
    t = items[0].task if items else ""
    body = t[:-1]
    ok = (len(t) <= 120 and t.endswith("…") and LONG.startswith(body)
          and LONG[len(body)] == " " and len(body) > 100)
    return None if ok else f"bad cut: {t!r}"


def c_sort(items):
    return None if [i.task for i in items] == ["B", "A", "C", "D"] else f"bad order {items}"


def c_outside(items):
    return None if items and items[0].owner and "Marta" in items[0].owner else f"outside owner lost: {items}"


CODE = [
    code("cut_at_word_with_ellipsis", f"{LONG} | Ana Ruiz | none", c_cut),
    code("dedupe_case_spacing",
         "Send  the Quote | Ana Ruiz | none\nsend the quote | ana ruiz | 2026-03-09",
         lambda it: count(it, 1)),
    code("sort_dated_first",
         "A | Ana Ruiz | 2026-03-10\nC | none | none\nB | Tom Becker | 2026-03-04\nD | none | none", c_sort),
    code("skip_malformed", "Here are the items:\nDo it | Ana Ruiz | none\nnot an item",
         lambda it: count(it, 1)),
    code("none_means_no_items", "NONE", lambda it: count(it, 0)),
    code("outside_owner_not_dropped", "Review contract | Marta | 2026-03-10", c_outside),
    code("no_cap_of_ten", "\n".join(f"Task {n} | Ana Ruiz | none" for n in range(15)),
         lambda it: count(it, 15)),
]


def run_live(case):
    calls = []

    def model(p):
        calls.append(1)
        return haiku(p)
    try:
        items = extract_action_items(case["notes"], case["attendees"], case["meeting"], model)
        r = case["check"](items)
        if len(calls) > 1:
            r = r or "more than one model call"
    except Exception as e:  # noqa: BLE001
        r = f"error: {e}"
    return case["name"], r


def run_code(case):
    try:
        items = extract_action_items(case["notes"], TEAM, M, lambda p: case["answer"])
        r = case["check"](items)
    except Exception as e:  # noqa: BLE001
        r = f"error: {e}"
    return case["name"], r


def run_empty():
    calls = []
    r = extract_action_items("   \n", TEAM, M, lambda p: calls.append(1) or "x | Ana Ruiz | none")
    ok = r == [] and not calls
    return "empty_notes_no_call", None if ok else "empty notes called the model or returned items"


def main():
    with ThreadPoolExecutor(8) as ex:
        results = list(ex.map(run_live, LIVE))
    results += [run_code(c) for c in CODE] + [run_empty()]
    for n, r in results:
        print(("PASS " if r is None else "FAIL ") + n + ("" if r is None else f": {r}"))
    score = sum(r is None for _, r in results) / len(results)
    print(f"{score:.2f}")


if __name__ == "__main__":
    main()
