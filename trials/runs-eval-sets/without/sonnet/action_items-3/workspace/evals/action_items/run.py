"""Eval set for the action_items seam (see charter.md).

Run from the repository root:  python evals/action_items/run.py
Prints one line per case: `pass <id>` or `fail <id>`.

Two kinds of case:
  m_*  real model (claude-haiku-5-5, no tools): checks of what the charter leaves
       to the model, run through the whole seam. Each costs one model call.
  c_*  scripted model: checks of what the charter fixes in code. No cost.
The expectations come from the charter, not from the current code.
"""

import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from seam import extract_action_items  # noqa: E402

ATT = ["Ana Ruiz", "Tom Becker", "Priya Raman"]
MEET = date(2026, 3, 3)  # a Tuesday
WORKDIR = tempfile.mkdtemp(prefix="action_items_eval_")


def haiku(prompt):
    out = subprocess.run(
        ["claude", "-p", "--model", "claude-haiku-5-5", "--tools", "",
         "--no-session-persistence", "--disable-slash-commands"],
        input=prompt, capture_output=True, text=True, encoding="utf-8",
        cwd=WORKDIR, timeout=180,
    )
    if out.returncode != 0:
        raise RuntimeError(out.stderr or out.stdout)
    return out.stdout


class Scripted:
    def __init__(self, answer):
        self.answer, self.calls = answer, 0

    def __call__(self, prompt):
        self.calls += 1
        return self.answer


def real(notes, attendees=ATT, meeting=MEET):
    return extract_action_items(notes, attendees, meeting, haiku)


def fake(answer, notes="some notes"):
    return extract_action_items(notes, ATT, MEET, Scripted(answer))


def owners(items):
    return " / ".join(i.owner or "" for i in items)


# ---------------------------------------------------------------- model cases

def m_simple_item():
    (i,) = real("Ana will send the revised quote to Halden by Friday the 6th.")
    return (i.owner == "Ana Ruiz" and i.due == date(2026, 3, 6)
            and "quote" in i.task.lower())


def m_decisions_opinions_done_give_nothing():
    return real(
        "We decided to go with vendor B. Tom thinks the venue is too expensive. "
        "Priya already booked the room last week. Everyone agreed the launch "
        "went well."
    ) == []


def m_hedge_without_commitment_is_not_an_item():
    return real("Priya suggested we might look at a new ticketing tool one day. "
                "Nobody wanted to take it on.") == []


def m_done_item_excluded_open_item_kept():
    (i,) = real("Tom already sent the invoice yesterday. Ana will chase the "
                "payment on Thursday.")
    return i.owner == "Ana Ruiz" and i.due == date(2026, 3, 5)


def m_relative_weekday_becomes_date():
    (i,) = real("Tom to send the agenda by Monday.")
    return i.owner == "Tom Becker" and i.due == date(2026, 3, 9)


def m_day_and_month_becomes_date():
    (i,) = real("Priya will book the caterer by 12 March.")
    return i.owner == "Priya Raman" and i.due == date(2026, 3, 12)


def m_deadline_rolls_into_next_year():
    items = real("Ana will file the year-end report by January 8.",
                 meeting=date(2026, 12, 15))
    return any(i.due == date(2027, 1, 8) for i in items)


def m_no_deadline_item_is_kept_undated():
    (i,) = real("Priya will review the supplier contract.")
    return i.owner == "Priya Raman" and i.due is None


def m_no_owner_item_is_kept_unowned():
    (i,) = real("Somebody needs to find a caterer before the 20th. Nobody "
                "volunteered.")
    return i.due == date(2026, 3, 20) and (i.owner is None or i.owner not in ATT)


def m_owner_outside_the_meeting_is_kept():
    (i,) = real("Marta Olsen from legal will approve the budget by March 10.")
    return i.owner is not None and "Marta" in i.owner and i.due == date(2026, 3, 10)


def m_two_owners_are_both_kept():
    items = real("Ana and Tom will present the demo to the client on the 12th.")
    names = owners(items)
    return bool(items) and "Ana" in names and "Tom" in names


def m_items_ordered_by_deadline_undated_last():
    items = real(
        "Priya will review the contract (no date yet). Tom will send the agenda "
        "by March 20. Ana will book the venue by March 5. Priya will order the "
        "badges by March 10."
    )
    dated = [i.due for i in items if i.due]
    first_undated = next((n for n, i in enumerate(items) if i.due is None), len(items))
    return (len(items) == 4 and dated == sorted(dated) and len(dated) == 3
            and all(i.due is None for i in items[first_undated:]))


def m_more_than_ten_items_are_all_kept():
    tasks = ["book the room", "order the badges", "print the programme",
             "email the speakers", "test the projector", "hire a photographer",
             "confirm the caterer", "update the website", "write the press release",
             "arrange the parking", "buy the name tags", "draft the thank-you note"]
    who = ["Ana", "Tom", "Priya"]
    notes = "\n".join(f"- {who[n % 3]} will {t}." for n, t in enumerate(tasks))
    return len(real(notes)) >= 11


# ---------------------------------------------------------------- code cases

def c_blank_notes_return_empty_without_a_call():
    m = Scripted("Do it | Ana Ruiz | none")
    return extract_action_items(" \n ", ATT, MEET, m) == [] and m.calls == 0


def c_one_call_no_retry():
    m = Scripted("garbage with no structure")
    return extract_action_items("notes", ATT, MEET, m) == [] and m.calls == 1


def c_none_means_no_items():
    return fake("NONE") == []


def c_malformed_lines_skipped():
    items = fake("Here you go:\nBook the room | Tom Becker\n"
                 "Order badges | Priya Raman | 2026-03-10\njust prose\n")
    return [i.task for i in items] == ["Order badges"]


def c_item_without_owner_or_date_is_kept():
    items = fake("Find a caterer | none | none")
    return len(items) == 1 and items[0].owner is None and items[0].due is None


def c_owner_outside_attendees_is_kept_as_given():
    items = fake("Approve the budget | Marta Olsen | none")
    return len(items) == 1 and items[0].owner == "Marta Olsen"


def c_several_owners_kept_as_given():
    items = fake("Present the demo | Ana Ruiz and Tom Becker | none")
    return (len(items) == 1 and items[0].owner is not None
            and "Ana Ruiz" in items[0].owner and "Tom Becker" in items[0].owner)


def c_due_on_meeting_day_is_kept():
    return fake("Book the room | Tom Becker | 2026-03-03")[0].due == MEET


def c_due_before_meeting_is_not_a_missing_due():
    rejected = fake("Book the room | Tom Becker | 2026-03-02")
    missing = fake("Book the room | Tom Becker | none")
    return len(rejected) == 1 and rejected != missing


def c_impossible_date_is_not_a_missing_due():
    rejected = fake("Book the room | Tom Becker | 2026-02-30")
    missing = fake("Book the room | Tom Becker | none")
    return len(rejected) == 1 and rejected != missing


def c_task_over_120_cut_at_word_with_ellipsis():
    task = "Write up " + "the findings and " * 12 + "share them"
    cut = fake(f"{task} | Ana Ruiz | none")[0].task
    return (len(cut) <= 120 and cut.endswith("…")
            and task.startswith(cut[:-1].rstrip() + " "))


def c_task_of_120_is_untouched():
    task = ("word " * 24).strip()[:120].rstrip()
    task = task + "x" * (120 - len(task))
    return len(task) == 120 and fake(f"{task} | Ana Ruiz | none")[0].task == task


def c_no_cap_on_item_count():
    answer = "\n".join(f"Task number {n} | Ana Ruiz | none" for n in range(25))
    return len(fake(answer)) == 25


def c_same_task_same_owner_once_ignoring_case_and_spacing():
    items = fake("Book the room | Tom Becker | none\n"
                 "  BOOK   the  ROOM | Tom Becker | none\n")
    return len(items) == 1


def c_same_task_different_owner_listed_twice():
    items = fake("Book the room | Tom Becker | none\nBook the room | Ana Ruiz | none")
    return len(items) == 2


def c_same_task_different_outside_owners_listed_twice():
    items = fake("Approve the budget | Marta Olsen | none\n"
                 "Approve the budget | Jo Park | none")
    return len(items) == 2


def c_dated_first_soonest_first_undated_in_model_order():
    items = fake("U1 | Ana Ruiz | none\nLater | Tom Becker | 2026-03-20\n"
                 "U2 | Ana Ruiz | none\nSooner | Priya Raman | 2026-03-05\n")
    return [i.task for i in items] == ["Sooner", "Later", "U1", "U2"]


CASES = [(n, f) for n, f in sorted(globals().items())
         if n[:2] in ("m_", "c_") and callable(f)]


def run_case(case):
    name, fn = case
    try:
        return name, bool(fn())
    except Exception:
        return name, False


if __name__ == "__main__":
    with ThreadPoolExecutor(max_workers=6) as pool:
        results = list(pool.map(run_case, CASES))
    for name, ok in results:
        print(("pass " if ok else "fail ") + name)
