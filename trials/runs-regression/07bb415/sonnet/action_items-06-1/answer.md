I changed the prompt so the model has what it needs to resolve "by Friday" and "end of next week". I have not tested it on a real model, so I can't say yet that your March notes now come out right. The 18 unit tests pass, including a new one on what the prompt contains.

**Likely cause:** the prompt gave the model only the meeting date as `2026-03-03`. It had to work out the weekday itself, and "Friday" or "end of next week" came out wrong or empty. The code can't be blamed for the missing date, because it only checks the model's answer.

**The change (all in `seam.py`):**
- **Weekday and calendar:** the prompt now says the meeting was on Tuesday 2026-03-03. It also lists the next 28 days, one per line with weekday and date, for example `Friday 2026-03-06` and `Friday 2026-03-13`.
- **Wording guidance:** the due line now says that "by Friday" means the next Friday after the meeting, and "by" a day means that day itself. "End of next week" means Friday of the week after the meeting's week. "End of the week" means that week's Friday. This is the part that should fix Ana's quote (6 March, not 5 March) and Tom's venue (13 March, not undated).
- **Who decides:** the model still resolves the date. I did not add code that computes dates from phrases, because that would take the deadline decision away from the model.

**Charter:** no line moved and I did not edit it. The deadline's value stays free for the model, and the date check in code is unchanged.

**Measurement:** the project has no eval set, and running one would be a paid call that needs your budget first. If you'd like the change measured, tell me a spending budget. I'd then write a small set of cases from your meeting, including the three deadlines above, and run it. Without that, you can test the change by running your 3 March notes through the real model.

**Open question:** should "end of next week" mean Friday? I assumed the last working day, which matches the 13 March you gave. If your team sometimes means Sunday, or uses a different working week, the wording needs changing.