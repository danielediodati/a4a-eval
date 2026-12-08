I've changed what the model is told about dates, but I haven't checked that it fixes your two deadlines. That would mean calling the model, which costs money, and there's no set of test cases for this step yet.

**Why it went wrong.** The list's deadlines are worked out by a model, which turns phrases like "by Friday" into dates. It was only ever given the meeting date as a bare number (2026-03-03), never the day of the week. So to read "by Friday" it first had to work out what day 3 March was, and it got that wrong: that's how Ana's quote landed on Thursday 5 March. The instructions also said to write "none" when no deadline was given, and the model read "end of next week" as no deadline. That's why Tom's venue had no date.

**What I changed** (in `seam.py`):
- The model is now told the meeting was on "Tuesday 2026-03-03".
- It gets a calendar of five weeks, starting with the meeting's week, one week per line from Monday to Sunday. "This Friday" is then Fri 2026-03-06 on the first line and "end of next week" is Fri 2026-03-13 on the second, with nothing to calculate.
- It's told that deadlines are often said relative to the meeting ("by Friday", "end of next week", "tomorrow"), and to work out the date rather than write "none".
- The day names are written out in the code, so the instructions read the same whatever language the computer is set to.

The model still decides which date each phrase means; the code still throws out any date that isn't real or falls before the meeting. The project's rules give that decision to the model, and this change only gives it better information to decide with, so the rules themselves are unchanged.

**What I checked:** all 18 tests pass, including a new one confirming that for your 3 March meeting the model is told the weekday and gets a calendar with 6 March and 13 March in it. I also printed the full instructions the model now receives. That shows the model has what it needs, not that it gets the dates right.

**Not done yet:**
- **Checking the model's actual answers.** Confirming the fix needs a set of test meetings with known correct deadlines, including yours, and runs against the real model. I can write that set if you'd like. Running it is paid, so we'd agree a spending limit before the first run.
- **The remaining risk.** Some phrases ("next Friday" said on a Wednesday, say) mean different dates to different people, and the model has to choose. Until it's been tested, a relative deadline can still come out wrong. The dates you write as calendar dates aren't affected by this change.

The folder isn't under version control, so nothing was committed.