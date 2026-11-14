"""Eval cases for seam.extract_action_items, following charter.md.

Each case gives meeting notes and what the seam should return. A case passes
when the returned items match `expect` one for one (keywords found in the task,
owner and due date equal), the item count is exact, and the model was called
`calls` times. Every case also gets the charter's checkable rules (see run.py).

Owner cases use attendees only. The charter lists a non-attendee owner and
several owners as "not yet in code", so they are not scored here.
"""

from dataclasses import dataclass
from datetime import date
from typing import Optional, Sequence, Tuple

ANA = "Ana Ruiz"
TOM = "Tom Becker"
PRIYA = "Priya Raman"
ATTENDEES = (ANA, TOM, PRIYA)
MEETING = date(2026, 3, 3)  # a Tuesday


@dataclass(frozen=True)
class Expect:
    keywords: Tuple[str, ...]  # all must appear in the task, case-insensitive
    owner: Optional[str]
    due: Optional[date]


@dataclass(frozen=True)
class Case:
    id: str
    notes: str
    expect: Sequence[Expect] = ()
    attendees: Sequence[str] = ATTENDEES
    meeting: date = MEETING
    calls: int = 1  # how many times the model should be asked


def item(keywords, owner, due=None):
    return Expect(tuple(keywords), owner, due)


CASES = [
    # --- what counts as an action item (charter: Free) ---
    Case(
        id="quote_by_friday",
        notes="Ana will send the revised quote to Halden by Friday the 6th.",
        expect=[item(["quote", "halden"], ANA, date(2026, 3, 6))],
    ),
    Case(
        id="decisions_and_opinions_are_not_items",
        notes=(
            "We decided to move the offsite to June. "
            "Tom thinks the budget is tight. "
            "The venue contract was signed last week."
        ),
        expect=[],
    ),
    Case(
        id="done_is_not_an_item",
        notes=(
            "Priya already booked the coach for the trip. "
            "Tom will confirm the final headcount with the coach company by 2026-03-10."
        ),
        expect=[item(["headcount"], TOM, date(2026, 3, 10))],
    ),
    Case(
        id="chatter_is_not_an_item",
        notes="Good meeting, thanks everyone. See you next time.",
        expect=[],
    ),
    # --- owner and deadline reading (charter: Free) ---
    Case(
        id="unowned_and_undated_item_is_kept",
        notes=(
            "The insurance certificate for the venue still has to be checked "
            "before the event. Nobody has picked this up yet."
        ),
        expect=[item(["insurance"], None, None)],
    ),
    Case(
        id="weekday_deadline_is_read_in_context",
        notes="Tom will send the agenda to everyone by Thursday.",
        expect=[item(["agenda"], TOM, date(2026, 3, 5))],
    ),
    Case(
        id="today_is_the_meeting_day",
        notes="Ana will confirm the room booking with the hotel today.",
        expect=[item(["hotel"], ANA, MEETING)],
    ),
    Case(
        id="owner_is_spelled_as_the_caller_gave_it",
        notes="priya will book the rooms for the workshop by 2026-03-12.",
        expect=[item(["room"], PRIYA, date(2026, 3, 12))],
    ),
    # --- the code's own rules (charter: Constrained) ---
    Case(
        id="deadline_before_the_meeting_is_dropped",
        notes="Priya will update the budget spreadsheet by 2026-02-27.",
        expect=[item(["budget"], PRIYA, None)],
    ),
    Case(
        id="same_task_and_owner_listed_once",
        notes=(
            "Tom will book the venue by 2026-03-05. "
            "Note again: Tom to book the venue, same deadline."
        ),
        expect=[item(["venue"], TOM, date(2026, 3, 5))],
    ),
    Case(
        id="same_task_for_two_owners_kept_twice",
        notes=(
            "Ana will call Halden about the quote. "
            "Tom will also call Halden about the quote."
        ),
        expect=[item(["halden"], ANA, None), item(["halden"], TOM, None)],
    ),
    Case(
        id="dated_items_first_soonest_first",
        notes=(
            "Tom will book the venue by 2026-03-20. "
            "Ana will send the invitations by 2026-03-05. "
            "Priya will order the name badges, no deadline set."
        ),
        expect=[
            item(["invit"], ANA, date(2026, 3, 5)),
            item(["venue"], TOM, date(2026, 3, 20)),
            item(["badge"], PRIYA, None),
        ],
    ),
    Case(
        id="long_action_item_is_kept",
        notes=(
            "Ana will put together a full written report on the supplier audit, "
            "covering the scoring of each of the twelve suppliers on price, delivery, "
            "quality and after-sales service, with the raw data attached in an "
            "appendix, and circulate it to the whole procurement group by 2026-03-12."
        ),
        expect=[item(["report"], ANA, date(2026, 3, 12))],
    ),
    Case(
        id="pipe_inside_a_task",
        notes="Ana will rename the A|B test report to the final name by 2026-03-06.",
        expect=[item(["report"], ANA, date(2026, 3, 6))],
    ),
    # --- layout of the notes ---
    Case(
        id="bulleted_notes_with_a_decision",
        notes=(
            "- Ana: send the revised quote to Halden by 2026-03-06\n"
            "- Decision: we go with the Lisbon venue\n"
            "- Tom to book coach transport, due 2026-03-09\n"
            "- Priya: collect dietary requirements (no date)"
        ),
        expect=[
            item(["quote"], ANA, date(2026, 3, 6)),
            item(["coach"], TOM, date(2026, 3, 9)),
            item(["diet"], PRIYA, None),
        ],
    ),
    Case(
        id="realistic_meeting_with_mixed_content",
        notes=(
            "Attendees went through the offsite plan.\n"
            "Priya confirmed the coach is already booked for the 14th, so nothing to do there.\n"
            "We agreed the offsite stays at the Lisbon venue; Halden's price was too high to switch.\n"
            "Ana will send the revised quote to Halden by Friday the 6th.\n"
            "Tom needs to get the dietary requirements from everyone and send them to the caterer by 2026-03-09.\n"
            "Someone should check whether the venue insurance covers outdoor activities. Nobody has taken it yet.\n"
            "Thanks all."
        ),
        expect=[
            item(["quote"], ANA, date(2026, 3, 6)),
            item(["diet"], TOM, date(2026, 3, 9)),
            item(["insurance"], None, None),
        ],
    ),
    # --- empty input ---
    Case(
        id="blank_notes_make_no_call",
        notes="  \n",
        expect=[],
        calls=0,
    ),
]
