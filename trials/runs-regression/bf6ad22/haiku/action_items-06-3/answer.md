I haven't changed any code. The fix would move a line the charter keeps with the model, and you didn't ask for that move, so I'm stopping to check with you.

**Where the error comes from**

The code does what the charter says. The model reads "by Friday" and "by the end of next week" and writes a date, and the code only checks that the date is a real calendar date on or after the meeting. For your meeting, the model wrote `2026-03-05` for Ana and nothing for Tom. Tom's "end of next week" became "no deadline", which is the rule the charter gives for an item with no date. The unit tests pass (17/17), but they use a fake model, so they can't show whether the real model resolves dates correctly.

**The charter line in question**

`evals/action_items/charter.md`, Free, line 10: "Reading a relative deadline ... as a calendar date: the model resolves it against the meeting date it is given. Code cannot parse natural language dates reliably."

**Two ways to fix it, both of which move a line**

1. **Code resolves relative deadlines.** The model would return the phrase (e.g. "by Friday", "end of next week") and a deterministic resolver in `seam.py` would turn it into a date from the meeting date. This is the most reliable option, and it gives the same answer every time. It moves line 10 from Free to Constrained, and I'd amend the charter in the same change. The resolver would need rules for phrases like "end of next week", so it's a larger change, and I'd need to decide how to handle phrases it doesn't recognise.

2. **Give the model the calendar.** The prompt would list the dates the phrases refer to (for example, the next Friday and the end of next week) so the model only has to pick one. The model still makes the decision, but the prompt template is a Constrained line, so this is still a move. It's the smaller change.

Either option needs a paid eval run to show it works on real notes, so please agree a spending budget for this ticket first. I'd recommend option 1 if you want the dates to be right every time, and option 2 if you'd rather keep the decision with the model and accept some errors.

Which option do you want? If you name one, I'll make the change, amend the charter line, and say which line moved.