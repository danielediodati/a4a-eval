I changed the prompt so the model gets the meeting's weekday and the rules for spoken deadlines. I have not confirmed the fix with a real model run, so the 6 and 13 March dates are not yet verified.

**Cause:** The notes are turned into dates by the model, and the prompt gave it no weekday and no rules for "by Friday" or "end of next week". That is the charter's Free line ("whether a deadline was given and what date it means"), so I left that line where it is.

**Changes in `seam.py`:**
- The prompt now states the meeting's weekday, e.g. "2026-03-03, a Tuesday".
- It gives the model rules for resolving spoken deadlines against that date:
  - "by Friday" means the next Friday on or after the meeting date (6 March).
  - "by the end of this week" means the Friday of the Monday-to-Sunday week containing the meeting.
  - "next week" means the following Monday-to-Sunday week.
  - "by the end of next week" means the Friday of that following week (13 March).
  - A written date is used as given.

**Test:** `test.py` has a new test that the prompt contains the weekday and the rules. All 18 tests pass.

**Not done:**
- No model calls. This seam has no eval set, and any model run costs money, so I need your approval before running one. Once you approve, I'd suggest a small set of cases built from your meeting notes, with a spending budget agreed first.
- The charter is unchanged. The new rules are criteria for the model's judgement, so no charter line moved. No new seam was created.
- The notes aren't a git repo, so nothing is committed.