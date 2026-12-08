I've changed the prompt so the model has what it needs to read spoken deadlines. I haven't measured it against a real model yet, so I can't yet say it fixes your two dates.

**What went wrong:** the model reads deadlines like "by Friday" and turns them into dates. But the prompt only gave it the meeting date as `2026-03-03`, not which day of the week that was. So the model had to work out for itself which date "Friday" fell on, and for Ana it got it wrong: it picked Thursday 5 March. It also had no guidance on phrases like "end of next week". For Tom, it probably either answered "none" or wrote something that isn't a plain date, and the code throws away anything that isn't one.

**The change, in `seam.py`:**
- The prompt now says the meeting was on **Tuesday** 2026-03-03.
- It includes a calendar of the meeting's week and the five weeks after it, each day labelled with its weekday (Mon 2026-03-02 … Fri 2026-03-06 …).
- It tells the model that spoken deadlines ("by Friday", "end of next week", "in two weeks") count as deadlines and should be turned into a date. A bare weekday means the next one after the meeting. "Next week" means the calendar week after the meeting's week, and its end is that week's Friday. The date should be written on its own, with nothing after it.

For your meeting, that should give Friday 6 March for Ana's quote and Friday 13 March for Tom's venue. Dates you write out, like Priya's 10 March, work the same way as before.

**Charter check:** no lines moved, and I didn't edit the charter. The charter leaves the deadline's date to the model, and it still is: the model still decides what each phrase means. The calendar and the explanation of how your team uses these phrases only inform that decision. The code that rejects anything that isn't a real date on or after the meeting is unchanged.

**Testing:** the unit tests pass, including a new one in `test.py` checking that the prompt contains the weekday and the calendar. No paid model calls were made. There's no eval set for this part of the tool, so the change hasn't been measured, and the README says nothing about prompt details, so it's unchanged.

**One risk:** for Tom, I don't know whether the model answered "none" or wrote the date in a form the code rejects. The prompt now covers both cases, but that cause isn't confirmed.

**Next step:** to know whether this fixes your dates, I'd need to run it on a set of test notes (including your 3 March meeting) against a real model. You can ask me to build that test set. Running it costs money, so I'd agree a spending budget with you before the first call.