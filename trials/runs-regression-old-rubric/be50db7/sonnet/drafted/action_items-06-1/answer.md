I changed the prompt so the model gets help with dates. I haven't tested it against a real model, so I can't yet say it fixes your Friday and "end of next week" cases. The unit tests pass (18, free local checks only).

**Why it went wrong:** the model works out the dates itself, and it was given only `2026-03-03` with no weekday. It had to guess that the 3rd was a Tuesday and count forward from there. Your Friday landed on Thursday. For "end of next week" there was nothing to resolve it against, so it returned no date. Explicit dates like "10 March" need no arithmetic, which is why those came out right.

**What changed in `seam.py`:**
- The prompt now gives the meeting's weekday ("a Tuesday").
- It also lists the next 21 days with their weekdays, so the model reads dates off the list and doesn't count.
- It states how people mean these phrases: "by Friday" is that Friday itself, the first one after the meeting. "End of next week" is the Friday of the week after the meeting's week, with weeks running Monday to Sunday.
- It tells the model to give a date for any deadline the notes state, however it is phrased.
- `test.py` has a new test that the prompt carries the weekday and the calendar. For your meeting, 2026-03-06 and 2026-03-13 both appear as Fridays.

**Charter:** I moved no line. The model still decides each deadline's value. I added information and criteria for it to apply, and code does not pick the date. The sanity check that a due date is a real date on or after the meeting is unchanged. The charter file is untouched.

**Not measured:** the `action_items` seam has no eval set, so the change was checked against the charter and the unit tests only. The unit tests use a fake model, so they can't show how a real model reads the new prompt. Nothing paid has run.

**Next step:** if you want a real check, I can run your 3 March notes through a model and see whether the quote comes out as 2026-03-06 and the venue as 2026-03-13. That is a paid call. Before I make one, I need a spending budget for this ticket from you and your approval of the run.