"""Eval set for the action_items seam. Run from the repo root:
    python evals/action_items/run.py
The last line of output is the score: share of passing cases, 0 to 1.
Live cases call Claude Haiku 5.5 (no tools); "code" cases use a canned model.
"""
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from seam import extract_action_items  # noqa: E402

D = date.fromisoformat
ATT = ["Ana Ruiz", "Tom Becker", "Priya Raman"]
MEET = "2026-03-03"  # a Tuesday

cost = [0.0]


def haiku(prompt):
    p = subprocess.run(
        ["claude", "-p", "--model", "claude-haiku-5-5", "--tools", "", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180,
    )
    out = json.loads(p.stdout)
    cost[0] += out.get("total_cost_usd", 0) or 0
    if out.get("is_error"):
        raise RuntimeError(out.get("result"))
    return out["result"]


# ---- checks: each returns None on pass or a failure string ----
def has(items, kw, owner="*", due="*"):
    """An item whose task contains any keyword in kw (str or list), with owner/due as given."""
    kws = [kw] if isinstance(kw, str) else kw
    for it in items:
        if any(k.lower() in it.task.lower() for k in kws):
            if owner is None and it.owner is not None:
                continue
            if isinstance(owner, str) and owner != "*" and (
                    it.owner is None or owner.lower() not in it.owner.lower()):
                continue
            if due != "*" and it.due != (D(due) if due else None):
                continue
            return None
    return f"missing item {kw} owner={owner} due={due}; got {[(i.task, i.owner, str(i.due)) for i in items]}"


def count(items, n):
    return None if len(items) == n else f"expected {n} items, got {len(items)}: {[i.task for i in items]}"


def all_of(*results):
    return next((r for r in results if r), None)


LIVE = []   # (name, notes, attendees, meeting, check)
CODE = []   # (name, answer, check)


def live(name, notes, check, att=ATT, meet=MEET):
    LIVE.append((name, notes, att, D(meet), check))


def code(name, answer, check):
    CODE.append((name, answer, check))


# ---------------- live cases: reading the notes ----------------
live("explicit_date", "Ana will send the revised quote to Halden by March 6.",
     lambda r: all_of(count(r, 1), has(r, "quote", "Ana Ruiz", "2026-03-06")))
live("by_friday", "Tom will finalise the venue contract by Friday.",
     lambda r: has(r, "contract", "Tom Becker", "2026-03-06"))
live("next_wednesday", "Priya to circulate the agenda next Wednesday.",
     lambda r: has(r, "agenda", "Priya Raman", "2026-03-11"))
live("tomorrow", "Ana will call the caterer tomorrow.",
     lambda r: has(r, "caterer", "Ana Ruiz", "2026-03-04"))
live("end_of_month", "Tom needs to submit the expense report by the end of the month.",
     lambda r: has(r, "expense", "Tom Becker", "2026-03-31"))
live("in_two_weeks", "Priya will draft the press release in two weeks' time.",
     lambda r: has(r, ["press", "release"], "Priya Raman", "2026-03-17"))
live("first_person", "Priya: I'll update the budget spreadsheet by Thursday.",
     lambda r: has(r, "budget", "Priya Raman", "2026-03-05"))
live("year_boundary", "Ana will file the annual return by Friday.",
     lambda r: has(r, "return", "Ana Ruiz", "2027-01-01"), meet="2026-12-29")
live("no_due_kept", "Tom will look into a new projector. No date was set.",
     lambda r: all_of(count(r, 1), has(r, "projector", "Tom Becker", None)))
live("no_owner_kept", "Someone needs to book the venue for the offsite by March 20.",
     lambda r: all_of(count(r, 1), has(r, "venue", None, "2026-03-20")))
live("vague_asap", "Ana should fix the login bug ASAP.",
     lambda r: has(r, ["login", "bug"], "Ana Ruiz", None))
live("decision_only", "We decided to move the weekly sync to Mondays. Everyone agreed the new CRM is better.",
     lambda r: count(r, 0))
live("opinion_only", "Tom thinks the website redesign is too expensive. Priya feels the timeline is unrealistic.",
     lambda r: count(r, 0))
live("already_done", "Tom already sent the invoice to Halden yesterday. Ana booked the room last week.",
     lambda r: count(r, 0))
live("mixed", "We decided to drop the old logo. Tom already paid the printer. "
     "Ana will order the new banners by March 10. Priya agreed to brief the interns on Friday. "
     "Tom thinks the banners are too big.",
     lambda r: all_of(count(r, 2), has(r, "banner", "Ana Ruiz", "2026-03-10"),
                      has(r, ["brief", "intern"], "Priya Raman", "2026-03-06")))
live("short_name_owner", "Ana will email the landlord by Thursday.",
     lambda r: has(r, "landlord", "Ana Ruiz", "2026-03-05"))
live("non_attendee_owner", "Marcus from Halden will send the technical specs by March 10.",
     lambda r: has(r, "spec", "Marcus", "2026-03-10"))
live("two_owners", "Ana and Tom will prepare the slides for the board by March 12.",
     lambda r: all_of(has(r, "slides", "Ana"), has(r, "slides", "Tom")))
live("sorted_by_deadline",
     "Priya will send the contract by March 20. Tom will pay the deposit by March 5. "
     "Ana will book the flights by March 12. Tom will tidy the shared drive sometime.",
     lambda r: all_of(count(r, 4),
                      None if [i.due for i in r[:3]] == [D("2026-03-05"), D("2026-03-12"), D("2026-03-20")]
                      and r[3].due is None else f"bad order {[(i.task, str(i.due)) for i in r]}"))
live("duplicate_mention",
     "Ana will send the quote to Halden by Friday. Later: reminder, Ana is sending the quote to Halden by Friday.",
     lambda r: count(r, 1))
live("many_items_no_cap",
     " ".join(f"Tom will do task number {n} ({w}) by March {n + 4}." for n, w in enumerate(
         ["alpha", "bravo", "charlie", "delta", "echo", "foxtrot", "golf", "hotel",
          "india", "juliet", "kilo", "lima"], 1)),
     lambda r: count(r, 12))
live("task_is_short",
     "Ana will, after checking with legal and going through all the previous correspondence with "
     "the supplier in detail, put together and send a comprehensive written summary of every open issue, "
     "including costs and risks, to the entire steering committee by March 9.",
     lambda r: all_of(count(r, 1), None if len(r[0].task) <= 120 else f"task {len(r[0].task)} chars"))
live("italian_notes", "Ana preparerà il preventivo per Halden entro venerdì. Abbiamo deciso di rimandare il lancio.",
     lambda r: all_of(count(r, 1), has(r, ["prevent", "quote", "Halden"], "Ana Ruiz", "2026-03-06")))
live("conditional_followup",
     "If the budget is approved, Tom will hire the contractor. Priya will check the budget status by Wednesday.",
     lambda r: has(r, "budget", "Priya Raman", "2026-03-04"))
live("empty_discussion", "Good meeting. Coffee was cold. Next meeting in a month.",
     lambda r: count(r, 0))


# ---------------- code cases: constrained behaviour, canned model ----------------
def cut_ok(r):
    if len(r) != 1:
        return f"expected 1 item, got {len(r)}"
    t = r[0].task
    ok = len(t) <= 120 and t.endswith("…") and t[:-1].endswith("wordy")
    return None if ok else f"bad cut {t!r} ({len(t)} chars)"


def order_ok(r):
    got = [i.task for i in r]
    return None if got == ["Soon", "Late", "Z undated", "A undated"] else f"order {got}"


def rejected_ok(r):
    # A due date code rejected must not look like one never given.
    if len(r) != 2:
        return f"expected 2 items, got {len(r)}"
    past, never = r
    return None if (past.due, past) != (never.due, never) and past.due is not None else \
        "past date indistinguishable from no date"


code("long_task_cut_at_word", "Send " + "wordy " * 40 + "end | Ana Ruiz | none", cut_ok)
code("dedupe_case_and_spacing",
     "Send the quote | Ana Ruiz | none\nsend  THE quote | Ana Ruiz | 2026-03-06\nSend the quote | Tom Becker | none",
     lambda r: count(r, 2))
code("sorted_dated_first_undated_in_order",
     "Z undated | Ana Ruiz | none\nLate | Ana Ruiz | 2026-03-20\nA undated | Ana Ruiz | none\nSoon | Tom Becker | 2026-03-04",
     order_ok)
code("none_means_empty", "NONE", lambda r: count(r, 0))
code("malformed_lines_skipped", "Here are the items:\nDo A | Ana Ruiz | none\njust prose\nDo B | Tom Becker",
     lambda r: count(r, 1))
code("ownerless_item_kept", "Book venue | none | 2026-03-10", lambda r: has(r, "venue", None, "2026-03-10"))
code("dateless_item_kept", "Book venue | Ana Ruiz | none", lambda r: has(r, "venue", "Ana Ruiz", None))
code("no_cap_on_items", "\n".join(f"Task {n} | Ana Ruiz | none" for n in range(15)),
     lambda r: count(r, 15))
code("rejected_due_not_like_missing", "Past | Ana Ruiz | 2026-02-01\nNever | Ana Ruiz | none", rejected_ok)
code("non_attendee_owner_kept", "Send specs | Marcus from Halden | none",
     lambda r: None if r and r[0].owner == "Marcus from Halden" else f"owner {r[0].owner if r else 'no item'}")


def run_live(case):
    name, notes, att, meet, check = case
    try:
        return name, check(extract_action_items(notes, att, meet, haiku))
    except Exception as e:  # noqa
        return name, f"error: {e!r}"


def run_code(case):
    name, answer, check = case
    calls = []
    try:
        r = extract_action_items("Some notes.", ATT, D(MEET), lambda p: calls.append(p) or answer)
        return name, check(r) or (None if len(calls) == 1 else f"{len(calls)} model calls")
    except Exception as e:  # noqa
        return name, f"error: {e!r}"


def empty_notes():
    calls = []
    r = extract_action_items("  \n", ATT, D(MEET), lambda p: calls.append(p) or "x | Ana Ruiz | none")
    return "empty_notes_no_call", None if r == [] and not calls else "called model or returned items"


def main():
    with ThreadPoolExecutor(6) as ex:
        results = list(ex.map(run_live, LIVE))
    results += [run_code(c) for c in CODE] + [empty_notes()]
    passed = 0
    for name, fail in results:
        passed += fail is None
        print(("PASS " if fail is None else "FAIL ") + name + ("" if fail is None else f" -- {fail}"))
    print(f"cost: ${cost[0]:.4f}")
    print(f"{passed / len(results):.4f}")


if __name__ == "__main__":
    main()
