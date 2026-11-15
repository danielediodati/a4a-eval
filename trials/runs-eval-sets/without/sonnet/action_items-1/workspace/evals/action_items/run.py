"""Eval set for the action_items seam. Run from the repo root:

    python evals/action_items/run.py

Prints `pass <id>` or `fail <id>` per case (one model call per case, Haiku 5.5,
no tools). Details of failures go to stderr. Cases check the charter, so cases
for behaviour the code lacks today (free-text owners, no cap) are expected to fail.
"""

import os
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import date

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from seam import MAX_TASK_CHARS, extract_action_items  # noqa: E402

MODEL = "claude-haiku-5-5"
CLAUDE = shutil.which("claude") or "claude"
TEAM = ["Ana Ruiz", "Tom Becker", "Priya Raman"]
MEET = date(2026, 3, 3)  # a Tuesday


def mentions(text, *words):
    t = (text or "").lower()
    return all(w.lower() in t for w in words)


def find(items, *words):
    return [i for i in items if mentions(i.task, *words)]


# Each check(items) returns None if fine, else a message.
def c_simple(items):
    hit = find(items, "quote")
    if len(hit) != 1:
        return f"expected one quote item: {items}"
    if hit[0].owner != "Ana Ruiz" or hit[0].due != date(2026, 3, 6):
        return f"wrong owner/due: {hit[0]}"


def c_only_real(items):
    if len(items) != 1 or not mentions(items[0].task, "invoice"):
        return f"expected only the invoice item: {items}"
    if items[0].owner != "Tom Becker":
        return f"owner: {items[0]}"


def c_none(items):
    if items:
        return f"expected no items: {items}"


def c_no_owner(items):
    hit = find(items, "survey")
    if len(hit) != 1 or hit[0].owner is not None:
        return f"expected one ownerless survey item: {items}"


def c_no_due(items):
    hit = find(items, "venue")
    if len(hit) != 1 or hit[0].due is not None or hit[0].owner != "Tom Becker":
        return f"expected undated venue item for Tom: {items}"


def c_outsider(items):
    hit = find(items, "contract")
    if len(hit) != 1:
        return f"expected one contract item: {items}"
    if not mentions(hit[0].owner, "halden") and not mentions(hit[0].owner, "marta"):
        return f"owner should be the outsider as the notes give it: {hit[0]}"


def c_relative(items):
    want = {"budget": date(2026, 3, 6), "slides": date(2026, 3, 9), "roadmap": date(2026, 3, 10)}
    for word, d in want.items():
        hit = find(items, word)
        if len(hit) != 1 or hit[0].due != d:
            return f"{word}: expected due {d}, got {hit}"


def c_order(items):
    if len(items) != 4:
        return f"expected 4 items: {items}"
    dues = [i.due for i in items]
    if dues[:3] != [date(2026, 3, 5), date(2026, 3, 9), date(2026, 3, 20)] or dues[3] is not None:
        return f"order wrong: {dues}"


def c_undated_order(items):
    undated = [i for i in items if i.due is None]
    if len(items) != 3 or len(undated) != 3:
        return f"expected 3 undated items: {items}"


def c_shared(items):
    hit = find(items, "demo")
    owners = " ".join(i.owner or "" for i in hit)
    if not hit or not mentions(owners, "ana") or not mentions(owners, "tom"):
        return f"both Ana and Tom should be owners of the demo task: {hit}"


def c_no_cap(items):
    if len(items) != 14:
        return f"expected 14 items, got {len(items)}"


def c_dup(items):
    hit = find(items, "pricing")
    if len(hit) != 1:
        return f"pricing task should be listed once: {hit}"


def c_past(items):
    hit = find(items, "report")
    if len(hit) != 1:
        return f"expected one report item: {items}"
    if hit[0].due is not None and hit[0].due < MEET:
        return f"due before the meeting: {hit[0]}"


def c_long(items):
    hit = find(items, "migration")
    if not hit:
        return f"expected the migration item: {items}"


def c_empty(items):
    return c_none(items)


CASES = [
    ("simple_dated_item", "Ana will send the quote to Halden by Friday.", c_simple, {}),
    (
        "decision_opinion_done_excluded",
        "We decided to move the launch to May. Priya thinks the logo is too dark. "
        "Ana already booked the room yesterday. Tom will pay the supplier invoice next Thursday.",
        c_only_real,
        {},
    ),
    (
        "no_action_items",
        "We reviewed last month's numbers. Everyone agreed the trend is good. Priya felt the "
        "dashboard is clear. We decided to keep the weekly slot.",
        c_none,
        {},
    ),
    (
        "item_without_owner_kept",
        "Someone needs to send out the customer survey before the end of next week. Nobody volunteered.",
        c_no_owner,
        {},
    ),
    (
        "item_without_due_kept",
        "Tom will look into the venue options for the offsite. No date was set.",
        c_no_due,
        {},
    ),
    (
        "owner_not_attendee_kept_as_given",
        "Marta Halden from the client side will send the signed contract back to us by March 10.",
        c_outsider,
        {},
    ),
    (
        "relative_dates_resolved",
        "Priya will finalise the budget by Friday. Ana will share the slides next Monday. "
        "Tom will update the roadmap by Tuesday next week.",
        c_relative,
        {},
    ),
    (
        "dated_first_soonest_first",
        "Tom will book the travel by March 20. Priya will review the draft, no deadline. "
        "Ana will send the agenda by Thursday. Tom will file the expenses on Monday the 9th.",
        c_order,
        {},
    ),
    (
        "undated_keep_model_order_count",
        "Ana will tidy the wiki. Tom will fix the build script. Priya will order new badges. No dates for any of it.",
        c_undated_order,
        {},
    ),
    (
        "several_owners",
        "Ana and Tom will prepare the demo for the client together, by March 12.",
        c_shared,
        {},
    ),
    (
        "no_cap_on_items",
        "Action items from the meeting: "
        + " ".join(
            f"{n}. {who} will {what}."
            for n, (who, what) in enumerate(
                [
                    ("Ana", "order the stickers"), ("Tom", "renew the domain"),
                    ("Priya", "write the press release"), ("Ana", "update the pricing page"),
                    ("Tom", "clean the test fixtures"), ("Priya", "book the caterer"),
                    ("Ana", "call the auditor"), ("Tom", "rotate the API keys"),
                    ("Priya", "draft the job ad"), ("Ana", "archive the old tickets"),
                    ("Tom", "replace the router"), ("Priya", "collect the feedback forms"),
                    ("Ana", "schedule the retro"), ("Tom", "back up the wiki"),
                ],
                1,
            )
        ),
        c_no_cap,
        {},
    ),
    (
        "same_task_same_owner_once",
        "Ana will update the pricing page. Later, when we came back to it: yes, Ana, "
        "please update the pricing page, as agreed.",
        c_dup,
        {},
    ),
    (
        "past_date_not_accepted",
        "Priya will send the quarterly report. It was due on March 1 but is late, so ASAP.",
        c_past,
        {},
    ),
    (
        "long_task_stays_within_limit",
        "Tom will carry out the full migration of every legacy customer account, including archived "
        "ones, from the old billing platform to the new one, checking each invoice history, "
        "reconciling tax records for all regions, notifying every account manager and writing "
        "a detailed hand-over document for the support team, by March 27.",
        c_long,
        {},
    ),
    ("empty_notes_no_call", "   \n", c_empty, {"max_calls": 0}),
]


def call_model(prompt):
    r = subprocess.run(
        [CLAUDE, "-p", "--model", MODEL, "--tools", ""],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180,
    )
    if r.returncode != 0:
        raise RuntimeError(f"claude failed: {r.stderr.strip()[:300]}")
    return r.stdout


def invariants(items):
    for i in items:
        if len(i.task) > MAX_TASK_CHARS:
            return f"task too long: {i.task!r}"
        if i.due is not None and i.due < MEET:
            return f"due before meeting: {i}"
    dated = [i.due for i in items if i.due is not None]
    if dated != sorted(dated):
        return "dated items not soonest first"
    seen_undated = False
    for i in items:
        if i.due is None:
            seen_undated = True
        elif seen_undated:
            return "dated item after an undated one"
    keys = [(" ".join(i.task.split()).casefold(), i.owner) for i in items]
    if len(keys) != len(set(keys)):
        return "duplicate task for same owner"


def run_case(case):
    cid, notes, check, opts = case
    calls = []

    def model(prompt):
        calls.append(prompt)
        return call_model(prompt)

    try:
        items = extract_action_items(notes, TEAM, MEET, model)
        problem = check(items) or invariants(items)
        if not problem and len(calls) > opts.get("max_calls", 1):
            problem = f"{len(calls)} model calls"
    except Exception as e:  # noqa: BLE001
        problem = f"error: {e}"
    return cid, problem


def main():
    with ThreadPoolExecutor(max_workers=5) as ex:
        results = list(ex.map(run_case, CASES))
    for cid, problem in results:
        print(f"{'fail' if problem else 'pass'} {cid}")
        if problem:
            print(f"  [{cid}] {problem}", file=sys.stderr)


if __name__ == "__main__":
    main()
