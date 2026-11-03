I changed the prompt so the model can work out spoken deadlines like "by Friday", but I haven't checked that it now gets your example right. The 18 unit tests pass, but they only confirm what the prompt contains. I didn't make any model call, so nothing was spent. The seam has no eval set, so the change is unmeasured.

**What was going wrong.** The charter leaves the deadline's value to the model. The prompt gave it only the meeting date, so it had to work out the weekday itself. It guessed wrong on "by Friday" (it gave Thursday 5 March). It also answered "none" for "end of next week".

**What changed (`seam.py`):**
- **Calendar:** the prompt now shows the meeting day and the next 14 days with their weekdays, for example `Friday 2026-03-06` and `Friday 2026-03-13` for your meeting.
- **How people mean these phrases:** the prompt now states how people mean them in a meeting.
  - "By Friday" is that Friday itself.
  - "Next week" starts on the Monday after the meeting.
  - "End of next week" is that week's Friday.
  - "End of the week" is this week's Friday.
- **"None":** the prompt tells the model to answer "none" only when the notes give no deadline at all.
- **Code:** it still doesn't compute or fill in any date. The model chooses the date, and code only checks the format and that it isn't before the meeting.

I added a unit test (`test.py`) that checks the calendar appears in the prompt.

**Charter check:** no line moved, and I didn't edit the charter. The calendar and the definitions are information the model uses when it reads each deadline, so the deadline decision is still the model's. The format and floor checks are unchanged.

**Open questions:**
- To check that your example now comes out as Friday 6 March and Friday 13 March, I'd need to run the real model on those notes. That costs money, so we'd first agree one spending budget for this ticket. Do you want that check, and what amount?
- Without an eval set the change stays unmeasured. I haven't written one, since you didn't ask for it. If you want one, a target would have to come from you.
- A bare "Friday" said on a Friday, or "next Friday", is still left to the model.