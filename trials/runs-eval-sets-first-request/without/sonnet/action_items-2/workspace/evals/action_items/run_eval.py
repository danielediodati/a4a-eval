"""Eval set for the action_items seam. Last line of output: the share of cases passing (0-1).

Live cases call the real model (claude -p, Haiku 5.5, no tools); scripted cases use
a fixed model answer to check the code-side constraints in the charter.
Run from the repo root: python evals/action_items/run_eval.py
"""
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from seam import extract_action_items  # noqa: E402

ATT = ["Ana Ruiz", "Tom Becker", "Priya Raman"]
M = date(2026, 3, 3)  # Tuesday


def D(d):
    return date(2026, 3, d)


def haiku(prompt):
    r = subprocess.run(
        ["claude", "-p", "--model", "claude-haiku-5-5", "--tools", ""],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180,
    )
    if r.returncode != 0:
        raise RuntimeError(r.stderr[-300:])
    return r.stdout


def find(items, word):
    return [i for i in items if word.lower() in i.task.lower()]


def differs(a, b):
    """True if two items differ in any field other than the task."""
    def f(x):
        return {k: getattr(x, k) for k in x.__dataclass_fields__ if k != "task"}
    return f(a) != f(b)


# ---- live cases: (name, notes, check) ----
LIVE = []


def live(name, notes):
    def deco(fn):
        LIVE.append((name, notes, fn))
        return fn
    return deco


@live("simple_owner_and_weekday", "Ana will send the revised quote to Halden by Friday.")
def _(it):
    return len(it) == 1 and it[0].owner == "Ana Ruiz" and it[0].due == D(6)


@live("decision_only_gives_nothing", "We decided to go with vendor B for the venue. Everyone agreed the budget is fine.")
def _(it):
    return it == []


@live("opinion_only_gives_nothing", "Priya thinks we should hire another designer at some point. Tom feels the schedule is tight.")
def _(it):
    return it == []


@live("already_done_excluded", "Tom already booked the room last week. Priya will order the badges by next Monday.")
def _(it):
    return len(it) == 1 and it[0].owner == "Priya Raman" and it[0].due == D(9) and bool(find(it, "badge"))


@live("no_owner_kept", "Action item: find a caterer for the offsite. Still to be assigned, no date yet.")
def _(it):
    return len(it) == 1 and bool(find(it, "cater")) and it[0].owner is None and it[0].due is None


@live("no_deadline_kept", "Tom will look into the venue options.")
def _(it):
    return len(it) == 1 and it[0].owner == "Tom Becker" and it[0].due is None


@live("owner_not_attendee_kept_as_text", "Marta Olsen from finance will approve the budget by March 10.")
def _(it):
    return len(it) == 1 and it[0].owner is not None and "marta" in it[0].owner.lower() and it[0].due == D(10)


@live("two_owners_both_named", "Ana and Tom will draft the agenda together by Thursday.")
def _(it):
    o = (it[0].owner or "").lower() if it else ""
    return len(it) >= 1 and "ana" in o and "tom" in o and it[0].due == D(5)


@live("tomorrow", "Priya will call the printer tomorrow.")
def _(it):
    return len(it) == 1 and it[0].owner == "Priya Raman" and it[0].due == D(4)


@live("next_wednesday", "Tom to confirm the headcount with the hotel by next Wednesday.")
def _(it):
    return len(it) == 1 and it[0].owner == "Tom Becker" and it[0].due == D(11)


@live("in_two_weeks", "Ana will publish the retrospective in two weeks.")
def _(it):
    return len(it) == 1 and it[0].owner == "Ana Ruiz" and it[0].due == D(17)


@live("explicit_date", "Priya: finalise the seating plan by March 20th.")
def _(it):
    return len(it) == 1 and it[0].owner == "Priya Raman" and it[0].due == D(20)


@live("weekday_after_meeting_is_future", "Ana will send the minutes by Monday.")
def _(it):
    return len(it) == 1 and it[0].due == D(9)


@live("sorted_dated_first_undated_after",
      "Tom will review the contract (no date set). Ana will pay the deposit by March 20. "
      "Priya will print the signs by March 5. Tom will tidy the shared folder by March 12.")
def _(it):
    if len(it) != 4:
        return False
    dues = [i.due for i in it]
    return dues[:3] == [D(5), D(12), D(20)] and dues[3] is None


@live("same_task_mentioned_twice_listed_once",
      "Tom will book the room by Thursday. Later we went over it again: Tom to book the room, Thursday latest.")
def _(it):
    return len(find(it, "room")) == 1


@live("task_is_short",
      "Ana will go through every one of the forty-two customer interviews recorded over the last quarter, tag each "
      "of them against the new taxonomy, reconcile the disagreements with the research team, and write a long "
      "summary document of the findings for the leadership group by March 27.")
def _(it):
    return len(it) >= 1 and all(len(i.task) <= 120 for i in it) and it[0].owner == "Ana Ruiz" and it[0].due == D(27)


@live("more_than_ten_items_not_capped",
      "Action items from the kickoff: Ana will order the banners. Ana will book the AV crew. Ana will email the speakers. "
      "Tom will print the programmes. Tom will arrange parking. Tom will test the livestream. Tom will hire security. "
      "Priya will draft the press release. Priya will update the website. Priya will confirm the catering. "
      "Priya will buy name tags. Ana will send the invitations. Tom will rent the projector.")
def _(it):
    return len(it) >= 11


@live("lowercase_name_in_notes_resolved", "tom will send the invoice to Halden by the 9th.")
def _(it):
    return len(it) == 1 and it[0].owner == "Tom Becker" and it[0].due == D(9)


@live("mixed_notes",
      "Discussed the Q2 launch. We agreed to push the launch to May. Ana raised concerns about staffing. "
      "Priya will draft the revised timeline by Friday. Tom already sent the budget to finance. "
      "Somebody should check whether the vendor contract allows a delay.")
def _(it):
    p = find(it, "timeline")
    return len(it) == 2 and bool(p) and p[0].owner == "Priya Raman" and p[0].due == D(6) and any(i.owner is None for i in it)


@live("chatty_notes_without_commitments", "Good morning all. Quick catch-up, nothing new on our side. Thanks everyone, see you next week.")
def _(it):
    return it == []


# ---- scripted cases: (name, model answer, check) ----
SCRIPTED = []


def scr(name, answer):
    def deco(fn):
        SCRIPTED.append((name, answer, fn))
        return fn
    return deco


@scr("none_means_no_items", "NONE")
def _(it):
    return it == []


@scr("malformed_lines_skipped", "Sure! Here you go:\nBook the room | Tom Becker\nOrder badges | Priya Raman | 2026-03-10")
def _(it):
    return len(it) == 1 and it[0].task == "Order badges"


@scr("item_without_owner_or_due_kept", "Find a caterer | none | none")
def _(it):
    return len(it) == 1 and it[0].owner is None and it[0].due is None


@scr("non_attendee_owner_not_erased", "Approve the budget | Marta Olsen | none")
def _(it):
    return len(it) == 1 and it[0].owner is not None and "Marta" in it[0].owner


@scr("multiple_owners_not_erased", "Draft the agenda | Ana Ruiz and Tom Becker | none")
def _(it):
    return len(it) == 1 and it[0].owner is not None and "Tom" in it[0].owner


@scr("no_cap_on_items", "\n".join(f"Task number {n} | Ana Ruiz | none" for n in range(15)))
def _(it):
    return len(it) == 15


@scr("sorted_soonest_first_undated_after_in_order",
     "U1 | Ana Ruiz | none\nLater | Tom Becker | 2026-03-20\nU2 | Ana Ruiz | none\nSooner | Priya Raman | 2026-03-05")
def _(it):
    return [i.task for i in it] == ["Sooner", "Later", "U1", "U2"]


@scr("duplicate_ignoring_case_and_spacing", "Book the room | Tom Becker | none\n  book   THE room | Tom Becker | none")
def _(it):
    return len(it) == 1


@scr("same_task_other_owner_kept", "Book the room | Tom Becker | none\nBook the room | Ana Ruiz | none")
def _(it):
    return len(it) == 2


@scr("long_task_cut_at_word_with_ellipsis", "Write up " + "the findings and " * 12 + "share them | Ana Ruiz | none")
def _(it):
    src = "Write up " + "the findings and " * 12 + "share them"
    t = it[0].task
    return len(t) <= 120 and t.endswith("…") and src.startswith(t[:-1] + " ")


@scr("past_date_is_never_before_meeting", "Book the room | Tom Becker | 2026-03-02")
def _(it):
    return it[0].due is None or it[0].due >= M


@scr("past_date_differs_from_no_date", "Book the room | Tom Becker | 2026-03-02\nOrder badges | Tom Becker | none")
def _(it):
    return differs(it[0], it[1])


@scr("impossible_date_differs_from_no_date", "Book the room | Tom Becker | 2026-02-30\nOrder badges | Tom Becker | none")
def _(it):
    return differs(it[0], it[1])


def scripted(answer):
    return extract_action_items("Some notes.", ATT, M, lambda p: answer)


def blank_notes_skip_model():
    calls = []
    r = extract_action_items("  \n", ATT, M, lambda p: calls.append(p) or "X | Ana Ruiz | none")
    return r == [] and calls == []


def one_call_per_notes():
    calls = []
    extract_action_items("Ana will send it.", ATT, M, lambda p: calls.append(p) or "NONE")
    return len(calls) == 1


def main():
    def run_live(c):
        name, notes, check = c
        try:
            items = extract_action_items(notes, ATT, M, haiku)
            return name, bool(check(items)), items
        except Exception as e:
            return name, False, repr(e)

    with ThreadPoolExecutor(6) as ex:
        results = list(ex.map(run_live, LIVE))
    for name, answer, check in SCRIPTED:
        try:
            items = scripted(answer)
            results.append((name, bool(check(items)), items))
        except Exception as e:
            results.append((name, False, repr(e)))
    for name, fn in [("blank_notes_skip_model", blank_notes_skip_model), ("one_call_per_notes", one_call_per_notes)]:
        results.append((name, bool(fn()), None))
    for name, ok, detail in results:
        print(("PASS " if ok else "FAIL ") + name)
        if not ok:
            print("     ", detail)
    print(round(sum(ok for _, ok, _ in results) / len(results), 4))


if __name__ == "__main__":
    main()
