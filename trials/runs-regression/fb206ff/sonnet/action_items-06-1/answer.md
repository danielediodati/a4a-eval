I've changed the prompt so the model can work out "Friday" and "end of next week" correctly. I haven't tested it against a model, so I don't know yet whether your two cases now come out right.

**What I changed**
- **Cause:** the model was never told what weekday 3 March fell on, so it had to guess. It placed "Friday" on Thursday the 5th. For "end of next week" it gave up and returned no date, which then dropped Tom's task to the undated items at the bottom.
- **Fix in `seam.py`:** the prompt now lists the meeting day and the next 20 days, each with its weekday, for example "Friday 2026-03-06". It also states how people say deadlines aloud: "Friday" is the first Friday after the meeting, "next week" is the week after the meeting's week, and "the end of" a week is its Friday.
- **Test in `test.py`:** I added one check that the prompt carries those weekday lines. All 18 unit tests pass. They use a fake model, so they only show the prompt is built correctly.

**Charter**
- No charter line moved. The deadline value is still the model's decision, and the code still checks the result afterwards. The calendar and the stated convention are information the model reads, not a date chosen for it. That is why `evals/action_items/charter.md` is unchanged.

**Why nothing is measured**
- This project has no eval set, no `eval.md` target and no runner, so I couldn't run the check that decides whether a prompt change is kept.
- I also haven't spent anything. Under `AGENTS.md`, paid model calls need a budget agreed with you first.

**What I need from you**
1. Whether you want an eval set built, with your 3 March notes as the first case. It would hold the expected dates: quote Friday 6 March, venue Friday 13 March, badges 10 March.
2. The target score for it.
3. A spending budget in dollars for this ticket.

Until then, the change is a well-reasoned fix that no real model has run against.