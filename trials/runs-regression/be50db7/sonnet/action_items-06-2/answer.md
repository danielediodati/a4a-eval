I changed the prompt so the model reads relative deadlines against a real calendar. I haven't confirmed it fixes your meeting, because that needs a paid model call. The 18 unit tests pass, including a new one for the calendar.

**Cause (my reading, not tested against a model):** the prompt gave the model only `2026-03-03`. It never said that was a Tuesday, so the model had to work out weekdays from memory. That fits "Friday" coming out as Thursday 5 March. It doesn't explain the missing date on Tom's task. The old prompt let the model write "none" for a loosely worded deadline, and "end of next week" is the likeliest case for that.

**What changed in `seam.py`:**
- **Meeting date:** it now carries the weekday, "Tuesday 2026-03-03".
- **Calendar:** the prompt lists the meeting's week and the two after it, with each day's weekday and date. For your meeting that includes Fri 2026-03-06 and Fri 2026-03-13.
- **Deadline wording guidance:** the `due` instruction tells the model to read spoken deadlines against that calendar. It also says the end of a week means its Friday, and that "none" is only for notes that give no deadline at all.

**Charter:** no line moved, so `evals/action_items/charter.md` is untouched. Turning "by Friday" into a date is still the model's decision. The code only supplies the calendar and does no date arithmetic on the notes. I chose not to add date parsing in code, because that would move a line the charter gives to the model and you didn't ask for that.

**Not measured:** the seam has no eval set, and I ran nothing paid. If you want the fix checked on your 3 March notes, the cheapest check is one model call per run, a few runs on the real notes. Tell me a spending budget for this ticket and which model to use, and I'll run it. I can also write a small eval set from your meeting if you want one.