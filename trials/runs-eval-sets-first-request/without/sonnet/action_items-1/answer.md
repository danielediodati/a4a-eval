The eval set is written and runs, but the seam scores about 0.77–0.79 against the 0.90 target. Two runs gave 0.765 and 0.794, after I fixed two mistakes in my own cases. The command, `python evals/action_items/run.py`, is on the first line of `evals/action_items/command.txt`. It runs 34 cases and prints per-case PASS/FAIL, then `N/34 passed`, then the score as the last line.

Of the 34 cases, 22 call Haiku 5.5 once each (`claude -p --model claude-haiku-5-5 --tools ""`) and score the parsed `ActionItem`s. The other 12 feed the seam a canned answer and check the constraints the charter fixes in code. Total spend was about $0.03 for roughly 45 Haiku calls.

The cases cover:
- **Reading the notes:** actions versus decisions, opinions and work already done, empty results, owner and deadline handling, prompt injection, and a Spanish case.
- **Deadlines:** "tomorrow", "next Monday", "in two weeks", a written date, end of month, and a year rollover.
- **Code constraints:** sorting, truncation, dedupe, pipes inside a task, junk lines and the `NONE` answer.
- **Call budget:** blank notes never reach the model, and there is exactly one model call.

## Failures
Most failures are the charter's "not yet in code" items, which the seam doesn't do yet:
- An owner who isn't an attendee becomes `None` (two cases).
- Several owners for one task become `None`.
- Items are capped at 10 (two cases).

Two more are model-side. In the year-rollover case, Haiku sometimes answers in prose instead of `task | owner | due`, so the seam returns an empty list. "Due: tomorrow" failed in one of the two runs, so Haiku's output varies a little between runs.

## Not covered
The charter says a deadline the code rejects must not look like one never given. `ActionItem` has no field that could show the difference, so I couldn't test it. I only check that a date before the meeting is dropped and a date on the meeting day is kept.

I didn't change `seam.py`.