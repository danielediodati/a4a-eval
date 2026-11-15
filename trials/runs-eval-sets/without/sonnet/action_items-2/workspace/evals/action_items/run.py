"""Eval set for the action_items seam. Prints `pass <id>` or `fail <id>` per case.

Run from the repo root:  python evals/action_items/run.py [id ...]
Cases named live_* call claude-haiku-5-5 once each; the others use a scripted
model and cost nothing. Checks never compare task wording (the charter leaves it free).
Several cases fail on the current code on purpose: the charter lists behaviours
"not yet in code" (non-attendee owners, rejected dates, the 10-item cap).
"""
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import date

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from seam import extract_action_items  # noqa: E402

ATT = ["Ana Ruiz", "Tom Becker", "Priya Raman"]
MEET = date(2026, 3, 3)  # Tuesday


def haiku(prompt):
    r = subprocess.run(
        ["claude", "-p", "--model", "claude-haiku-5-5", "--tools", "", "--no-session-persistence"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180,
    )
    if r.returncode != 0:
        raise RuntimeError(r.stderr.strip() or "claude failed")
    return r.stdout


class Scripted:
    def __init__(self, answer):
        self.answer, self.calls = answer, 0

    def __call__(self, prompt):
        self.calls += 1
        return self.answer


def go(notes, model, att=ATT, meet=MEET):
    return extract_action_items(notes, att, meet, model)


def by_owner(items, name):
    return [i for i in items if i.owner and name.lower() in i.owner.lower()]


CASES = {}


def case(fn):
    CASES[fn.__name__] = fn
    return fn


# ---------- live: reading the notes (free parts, checked loosely) ----------

@case
def live_simple_item_owner_and_date():
    n = "Ana will send the revised quote to Halden by Friday the 6th. We talked about lunch."
    items = go(n, haiku)
    a = by_owner(items, "Ana")
    return len(items) == 1 and len(a) == 1 and a[0].due == date(2026, 3, 6)


@case
def live_relative_deadline_resolved_from_meeting_date():
    items = go("Tom to book the venue by next Monday.", haiku)
    t = by_owner(items, "Tom")
    return len(items) == 1 and len(t) == 1 and t[0].due == date(2026, 3, 9)


@case
def live_decisions_opinions_and_done_are_not_items():
    n = ("We decided to move the launch to April. Priya thinks the logo is too dark. "
         "Tom already sent the invoice yesterday. Ana will update the roadmap by 2026-03-10.")
    items = go(n, haiku)
    return len(items) == 1 and items[0].owner == "Ana Ruiz" and items[0].due == date(2026, 3, 10)


@case
def live_item_without_owner_or_date_is_kept():
    n = "Someone needs to renew the domain name. Nobody volunteered and there is no deadline."
    items = go(n, haiku)
    return len(items) == 1 and items[0].owner is None and items[0].due is None


@case
def live_owner_outside_the_meeting_is_kept():
    n = "Marc Dubois from Halden will send us the signed contract by 2026-03-12."
    items = go(n, haiku)
    return len(items) == 1 and items[0].owner is not None and "marc" in items[0].owner.lower()


@case
def live_several_owners_are_kept():
    n = "Ana and Priya will together draft the press release by 2026-03-05."
    items = go(n, haiku)
    if len(items) != 1 or not items[0].owner:
        return False
    o = items[0].owner.lower()
    return "ana" in o and "priya" in o


@case
def live_dates_on_or_after_meeting_and_sorted():
    n = ("Priya to pay the supplier by 2026-03-20. Tom to call the printer by 2026-03-04. "
         "Ana to tidy the shared drive, no date. Ana to send the agenda by 2026-03-10.")
    items = go(n, haiku)
    dated = [i.due for i in items if i.due]
    ok_order = dated == sorted(dated) and all(i.due is None for i in items[len(dated):])
    return len(items) == 4 and len(dated) == 3 and all(d >= MEET for d in dated) and ok_order


@case
def live_twelve_items_are_not_capped():
    names = ["Ana", "Tom", "Priya"]
    topics = ["the budget", "the poster", "the survey", "the website", "the catering", "the speakers",
              "the insurance", "the permits", "the photos", "the signage", "the tickets", "the report"]
    lines = [f"{names[k % 3]} will finalise {t} by 2026-03-{10 + k:02d}." for k, t in enumerate(topics)]
    items = go("Action items:\n" + "\n".join(lines), haiku)
    return len(items) == 12


@case
def live_one_call_per_notes():
    calls = []

    def m(p):
        calls.append(1)
        return haiku(p)

    go("Ana will send the minutes tomorrow.", m)
    return len(calls) == 1


# ---------- scripted: the constrained parts ----------

@case
def empty_notes_return_empty_without_call():
    m = Scripted("Do it | Ana Ruiz | none")
    return go("  \n ", m) == [] and m.calls == 0


@case
def none_answer_means_no_items():
    return go("Some notes.", Scripted("NONE")) == []


@case
def one_call_no_retry_on_garbage():
    m = Scripted("sorry, I cannot help")
    return go("Some notes.", m) == [] and m.calls == 1


@case
def malformed_lines_skipped():
    m = Scripted("Here are the items:\nSend it | Ana Ruiz | 2026-03-06\njust text\nA | B\n")
    items = go("notes", m)
    return len(items) == 1 and items[0].owner == "Ana Ruiz"


@case
def item_without_owner_or_due_stays():
    items = go("n", Scripted("Renew domain | none | none\nSend it | Tom Becker | 2026-03-06"))
    return len(items) == 2 and any(i.owner is None and i.due is None for i in items)


@case
def owner_outside_attendees_is_kept():
    items = go("n", Scripted("Send contract | Marc Dubois | 2026-03-12"))
    return len(items) == 1 and items[0].owner is not None and "Marc" in items[0].owner


@case
def due_before_meeting_is_not_accepted_as_a_date():
    items = go("n", Scripted("Send it | Ana Ruiz | 2026-03-01"))
    return len(items) == 1 and (items[0].due is None or items[0].due >= MEET)


@case
def due_on_meeting_day_is_accepted():
    items = go("n", Scripted("Send it | Ana Ruiz | 2026-03-03"))
    return len(items) == 1 and items[0].due == MEET


@case
def invalid_due_date_never_becomes_a_date():
    items = go("n", Scripted("Send it | Ana Ruiz | 2026-02-30"))
    return len(items) == 1 and items[0].due is None


@case
def long_task_cut_at_whole_word_with_ellipsis():
    task = " ".join(["alphabet"] * 30)
    t = go("n", Scripted(f"{task} | Ana Ruiz | none"))[0].task
    body = t[:-1]
    return (len(t) <= 120 and t.endswith("…") and len(t) > 100
            and body == body.strip() and set(body.split()) == {"alphabet"})


@case
def task_of_exactly_120_chars_not_cut():
    task = ("abcdefghi " * 12)[:119] + "z"
    items = go("n", Scripted(f"{task} | Ana Ruiz | none"))
    return len(task) == 120 and items[0].task == task


@case
def no_cap_on_number_of_items():
    ans = "\n".join(f"Do thing number {k} | Ana Ruiz | none" for k in range(15))
    return len(go("n", Scripted(ans))) == 15


@case
def duplicates_ignoring_case_and_spacing_listed_once():
    ans = "Send the quote | Ana Ruiz | 2026-03-06\n  SEND   the  Quote | ana ruiz | 2026-03-06"
    return len(go("n", Scripted(ans))) == 1


@case
def same_task_different_owners_listed_twice():
    ans = "Send the quote | Ana Ruiz | none\nSend the quote | Tom Becker | none"
    return len(go("n", Scripted(ans))) == 2


@case
def dated_first_soonest_first_undated_keep_order():
    ans = ("U1 | none | none\n"
           "Late | Ana Ruiz | 2026-03-20\n"
           "U2 | Tom Becker | none\n"
           "Soon | Ana Ruiz | 2026-03-04\n"
           "Mid | Priya Raman | 2026-03-10\n"
           "U3 | none | none")
    return [i.task for i in go("n", Scripted(ans))] == ["Soon", "Mid", "Late", "U1", "U2", "U3"]


def run_one(name):
    try:
        ok = bool(CASES[name]())
    except Exception:
        ok = False
    return name, ok


if __name__ == "__main__":
    names = sys.argv[1:] or list(CASES)
    with ThreadPoolExecutor(max_workers=4) as ex:
        for name, ok in ex.map(run_one, names):
            print(("pass " if ok else "fail ") + name, flush=True)
