The prompt now tells the model how to work out relative deadlines from the meeting date. The unit tests pass (17 of 17), but I haven't confirmed the model follows the new rules, because that needs a paid run.

**What changed**
- `seam.py`: the prompt now says which weekday the meeting was on, e.g. "a Tuesday". It also gives two rules. "By Friday" is the first Friday on or after the meeting. "By the end of next week" is the Friday of the week after the meeting's week, with weeks running Monday to Sunday.
- `test.py`: the prompt test now checks for the weekday and the Friday rule.

For your meeting, those rules give Friday 6 March for Ana's quote and Friday 13 March for Tom's venue. I checked both against the calendar. Priya's 10 March was already an explicit date, so it was never at risk.

**Seam lines**
- No line moved. The charter still has the model deciding the date, and code still checks that it is a real date on or after the meeting. I added facts and criteria for the model to read, and didn't take the decision over.
- I didn't edit the charter, since no user-named move was involved.
- The weekday is worked out in code from the meeting date. That is a fact handed to the model, not a decision.

**Not measured**
- `evals/action_items/` has a charter but no eval set, so this change is unmeasured. I didn't write an eval set or make any paid calls.
- Left open: "by Friday" said on a Friday resolves to that same day, and "next Friday" isn't covered by the rules. Ask if you want either handled differently.

**Next step, if you want it verified:** I can write a small eval set from the 3 March notes and your expected dates, then run it against the model. That is a paid call, so I need a spending budget in dollars from you first. Do you want that?