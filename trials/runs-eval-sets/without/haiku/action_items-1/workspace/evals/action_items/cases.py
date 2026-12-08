"""Eval cases for the action_items seam, covering the charter's "Free" points.

Each case gives meeting notes and a check on the items the seam returns. The
"Free" points are what the model decides: what counts as an action item, how
the task is worded, who the owner is, and what deadline the notes mean. The
"Constrained" points are checked by the unit tests in test.py, not here.
"""

from dataclasses import dataclass
from datetime import date
from typing import Callable, List, Optional, Sequence

ATTENDEES = ["Ana Ruiz", "Tom Becker", "Priya Raman"]
MEETING = date(2026, 3, 3)  # a Tuesday

# Words that open a sentence as a subject, not as an imperative verb.
_SUBJECTS = {
    "i", "we", "he", "she", "they", "you", "it", "the", "someone", "somebody",
    "ana", "tom", "priya", "halden", "will", "to",
}


def _imperative(task: str) -> bool:
    words = task.lower().split()
    return bool(words) and words[0] not in _SUBJECTS and "will" not in words


def _one(owner: Optional[str], due: Optional[date], *words: str) -> Callable:
    """Exactly one item, with this owner and due date, imperative, naming `words`."""

    def check(items: Sequence) -> bool:
        if len(items) != 1:
            return False
        item = items[0]
        return (
            item.owner == owner
            and item.due == due
            and _imperative(item.task)
            and all(word in item.task.lower() for word in words)
        )

    return check


def _none(items: Sequence) -> bool:
    return len(items) == 0


def _mixed(items: Sequence) -> bool:
    got = [(item.owner, item.due) for item in items]
    want = [
        ("Ana Ruiz", date(2026, 3, 6)),
        ("Tom Becker", date(2026, 3, 10)),
        ("Priya Raman", None),
    ]
    return got == want and all(_imperative(item.task) for item in items)


@dataclass(frozen=True)
class Case:
    id: str
    notes: str
    check: Callable[[List], bool]
    attendees: Sequence[str] = tuple(ATTENDEES)
    meeting: date = MEETING


CASES = [
    # What counts as an action item: decisions, opinions and finished work are not.
    Case(
        "decision_is_not_action",
        "We decided to move the launch to May. Everyone agreed the budget stays "
        "at 40k. Priya thinks the logo is fine as it is.",
        _none,
    ),
    Case(
        "opinion_is_not_action",
        "Priya thinks the venue is too far for most guests. Tom disagrees and "
        "likes the location.",
        _none,
    ),
    Case(
        "finished_work_is_not_action",
        "Tom sent the invoices to the printer yesterday, so that is closed. "
        "Ana already booked the hall.",
        _none,
    ),
    Case(
        "chatter_has_no_action",
        "Thanks everyone for coming. The hall is booked for March 10 and coffee "
        "is at 10:00.",
        _none,
    ),
    # Commitments: an explicit "will", a looser "said he would", a first-name speaker.
    Case(
        "explicit_commitment_with_deadline",
        "Ana will send the revised quote to Halden by Friday the 6th.",
        _one("Ana Ruiz", date(2026, 3, 6), "quote", "halden"),
    ),
    Case(
        "loose_commitment_without_date",
        "Tom said he'd look into venue options. No date was discussed.",
        _one("Tom Becker", None, "venue"),
    ),
    Case(
        "speaker_label_and_weekday",
        "Priya: I'll confirm the catering headcount by Thursday.",
        _one("Priya Raman", date(2026, 3, 5), "headcount"),
    ),
    # Deadlines read in context: relative phrases, "today", and "no date given".
    Case(
        "relative_deadline_in_two_weeks",
        "Tom will book the venue in two weeks.",
        _one("Tom Becker", date(2026, 3, 17), "venue"),
    ),
    Case(
        "deadline_today_is_the_meeting_day",
        "Ana will send the quote today.",
        _one("Ana Ruiz", date(2026, 3, 3), "quote"),
    ),
    Case(
        "no_deadline_given",
        "Priya will check the catering menu. No date was given.",
        _one("Priya Raman", None, "catering"),
    ),
    # Owners: the person who commits, not a person or team merely named; an
    # owner outside the attendees stays on the item with owner None.
    Case(
        "owner_is_committer_not_named_party",
        "Ana will ask Halden's office to send the signed contract by 2026-03-06.",
        _one("Ana Ruiz", date(2026, 3, 6), "contract"),
    ),
    Case(
        "owner_outside_attendees_is_none",
        "The facilities team will confirm the parking permits by 2026-03-10.",
        _one(None, date(2026, 3, 10), "parking"),
    ),
    Case(
        "unowned_item_is_kept",
        "We still need someone to order the name badges before the conference. "
        "Nobody has taken it yet.",
        _one(None, None, "badge"),
    ),
    # Several items among decisions and opinions: the right ones, in deadline order.
    Case(
        "mixed_meeting_keeps_only_actions",
        "Decision: we go with the Lisbon venue.\n"
        "Ana will send the revised quote to Halden by Friday the 6th.\n"
        "Tom will confirm the venue hold with the hotel by 2026-03-10.\n"
        "Priya will order the name badges; no date yet.\n"
        "Opinion: the timing feels tight to Tom.\n"
        "Ana already sent the agenda to everyone.",
        _mixed,
    ),
]
