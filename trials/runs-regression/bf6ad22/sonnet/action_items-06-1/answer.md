I changed the prompt so the model has what it needs to resolve spoken deadlines. I haven't checked the fix against a real model, so I don't know yet whether Ana's and Tom's dates now come out right.

**Likely cause.** The prompt gave the model only `2026-03-03`. It had to work out for itself that this is a Tuesday and which date "Friday" or "next week" falls on. Weekday arithmetic is where models slip, so Friday became Thursday. For "end of next week" it gave no date at all. Calendar dates like "10 March" need no arithmetic, which is why those came out right.

**Changes in `seam.py`**
- The meeting date is now sent with its weekday ("Tuesday 2026-03-03").
- The prompt now includes a three-week calendar with the meeting day marked. The code generates it, so it isn't computed by the model.
- Two criteria were added. "By Friday" is that Friday, not the day before. "End of next week" is the last working day of the week after the meeting's week. The model is also told that a deadline given in words still needs a date.
- The model still decides the actual date. Nothing in the code picks the date for it.

**Checks.** I added a unit test that the prompt carries the weekday and the dates for 6 March and 13 March. All 18 tests pass. With your meeting's date, the calendar puts Friday 6 March and Friday 13 March in front of the model.

**Charter.** The deadline value is a decision the charter lists as free, and it stays free. You didn't ask to move any line, so I left `charter.md` unchanged. No new seam was created.

**Not done**
- No paid model call was made, and there is no eval set for this seam. So I can't yet say how often the prompt gets these phrases right.
- I'd suggest an eval set with cases like yours: "by Friday", "end of next week", "next Tuesday", "tomorrow", and meetings held on different weekdays. Writing it is free, but running it on a real model costs money. Before any run, we'd need to agree a budget for this ticket. Do you want me to go ahead?