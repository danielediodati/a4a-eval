I changed the prompt so the model reads these deadlines correctly, but I haven't checked that it does. Nothing paid has run, and the unit tests only check the prompt's wording. The 17 unit tests pass.

**Cause.** The prompt gave the model only the meeting date (`2026-03-03`), not the weekday. It also had no guidance on how to read "by Friday" or "end of next week". So it did its own calendar arithmetic and landed a day early on Ana's quote. On Tom's venue it found no calendar date and answered "none". Explicit dates like Priya's 10 March never needed any of that, which is why only those came out right.

**Change, in `seam.py`.**
- The prompt now names the weekday of the meeting: "held on Tuesday 2026-03-03". The weekday comes from a fixed English list, not the system locale.
- The prompt now has a short "Reading deadlines" paragraph:
  - "By Friday" means that Friday itself, not the day before.
  - A bare weekday means its next occurrence after the meeting.
  - Weeks run Monday to Sunday, and "next week" is the week after the meeting's week.
  - "The end of" a week is its last working day.
  - Phrases like these are deadlines, so the model should work them out rather than answer "none".
- `test.py` now also checks that the weekday is in the prompt.

**Charter.** No line moved, and I left `charter.md` unchanged. The deadline's value stays the model's free decision. The new text defines terms for the model to apply to each note. It doesn't give the answer, and there is no date resolver in code. Weekday-plus-date is context the model reads. The date checks in code (real date, not before the meeting) are as they were.

**Not measured.** The seam has no eval set (`cases.jsonl`, grader, bars). I can't say whether your March notes now give Friday 6 March and Friday 13 March. If you want an eval set, ask for one and the `eval` skill will write it. Running it against a real model costs money, so we would first agree a budget for the whole ticket.

**Check in the meantime.** The cheapest check is to run your March notes once through your real model. If you approve a small budget, I can do that single call, or you can run it yourself. A model that still gets "end of next week" wrong would be a failure under the current charter.

I did not commit anything, since this directory isn't a git repository.