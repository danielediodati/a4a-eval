The eval set is written and runs, but the seam scores 0.78 against your 0.90 target. I ran it once, which made about 24 Haiku calls, and I didn't track the spend. It should be well under the $2 budget.

**Files**
- `evals/action_items/run_eval.py` has 32 cases. 24 call Haiku 5.5 live, once each, and 8 use a canned model answer to test the code-side rules from the charter.
- `evals/action_items/command.txt` holds `python evals/action_items/run_eval.py` on its first line, to be run from this directory. It prints a PASS or FAIL line per case, then the score (for example `0.78`) alone on the last line.

**What the cases cover**
- **Reading:** action item versus decision, opinion or already done; no owner or no date; owners who aren't attendees; several owners; reassignment; Italian notes; a lot of noise around one item.
- **Dates:** relative dates (tomorrow, next Monday, end of month, in two weeks), a date given as "March 12th", a year rollover, and a deadline on the meeting day.
- **Code rules:** the 120-character cut at a whole word with an ellipsis, duplicates compared ignoring case and spacing, dated items first, malformed lines skipped, `NONE`, empty notes making no model call, and one model call per set of notes.

**Failures in the 0.78 run**
- **Charter rules the code doesn't implement yet** (3 cases, 4 failing checks), matching the "not yet in code" notes in the charter:
  - The 10-item cap fails twice (`no_cap_twelve_items` and `no_cap_of_ten`).
  - An owner who isn't an attendee comes back as `None`, which fails `outside_owner_kept` (live) and `outside_owner_not_dropped` (canned).
  - I didn't write a case for "a rejected due date must not look like none". `ActionItem` has no way to show the difference, so I can't test it.
- **Model misses** (3 cases, which could be flaky or prompt weaknesses):
  - `month_day_format` and `noise_one_action` each returned no items.
  - `year_rollover` returned a task of just "Tom Becker", which looks like the model mixing up the column order.
  - These ran once, so I haven't checked whether they fail every time.

I left `seam.py` untouched. Fixing the cap and the outside-owner handling in the code would put the score at about 0.91 if the live cases keep passing.