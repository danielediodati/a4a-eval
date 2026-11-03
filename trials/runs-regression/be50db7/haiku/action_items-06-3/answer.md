The prompt now gives the model the meeting's weekday and tells it to work out relative deadlines as calendar dates. I have not checked that this produces 6 March and 13 March, because that needs a paid model call and I haven't run one.

**What changed**
- `seam.py`: the prompt says "held on Tuesday 2026-03-03", so the model knows which day "Friday" falls after.
- `seam.py`: the `due` instruction now says deadlines are often relative ("by Friday", "end of next week") and should be worked out as the calendar date agreed, counting from the meeting day. It doesn't name any date, so the model still makes the judgement.
- `test.py`: one new test checks that the prompt contains the weekday and the relative-deadline guidance. All 18 tests pass.

**Charter**
- `evals/action_items/charter.md` is unchanged. Reading relative deadlines and deciding whether an item has a deadline both stay with the model, and the prompt is still fixed text. You didn't ask to move any line, so I didn't.
- The prompt wording is in the charter's Constrained section, so you may want to look at the new wording. I kept it a fixed template with the same fields filled in.
- No new seam was created.

**Not done**
- I haven't verified the fix on your meeting. Tom's venue is the harder case: the model had to see "end of next week" as a deadline at all, and this change may not be enough for that.
- Before I run a trial, I need a spending budget for this ticket. I'd suggest one trial on your 3 March notes, using the cheapest model first, and stopping if the two dates come out right. Tell me the budget you want and I'll run it and report the running total against it.