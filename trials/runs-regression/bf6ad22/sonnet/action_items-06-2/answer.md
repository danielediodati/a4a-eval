I changed the prompt so the model has what it needs to date "by Friday" and "end of next week". I haven't confirmed that it now gets your 3 March notes right, because that needs a real model call. The 18 local unit tests pass, and they use a fake model.

**Likely causes**
- The prompt gave the model only `2026-03-03`. It had to work out the weekday itself, which models often get wrong. That fits Ana's quote landing on Thursday the 5th.
- The prompt said nothing about how to read "by Friday" or "end of next week". It also never told the model that every deadline someone gave needs a date. The model likely left Tom's blank because "end of next week" didn't map to one day.
- Dates written as calendar dates such as "10 March" need no weekday reasoning, which is why those came out right.

**Changes in `seam.py`**
- The prompt now has a calendar of the meeting day and the 21 days after it, with weekdays (`Tuesday 2026-03-03 (the meeting)`, `Wednesday 2026-03-04`, and so on).
- The `due` instructions now say to work from that calendar. They say "by Friday" means that Friday itself, the first one after the meeting. They say "end of next week" means the Friday of the week after the meeting's week. They also say every deadline someone gave must get a date.
- I added a test in `test.py` that checks the prompt carries the calendar. For your meeting, Friday 6 March and Friday 13 March are both in it.

**Charter**
- Nothing moved. The deadline's value is still the model's decision, and code still does no date arithmetic on natural language. The calendar and the reading hints only inform the model's choice, so I left `charter.md` as it was.
- Treating "end of next week" as Friday is a convention I took from your example. If your team means something else, such as Thursday, tell me.

**Checking it with a real model**
- Running it is paid, so I need your approval first. There is also no eval set for this seam yet.
- I suggest one budget for this ticket: a single run of your 3 March notes on whichever model you use, which is one call. Tell me the model and a budget cap, and I'll run it and report whether the three dates come out as 6 March, 13 March and 10 March.
- Writing a small eval set of spoken-deadline cases, so this stays fixed, is a separate step. I'll do it if you ask for it.