I wrote the eval set. It scores 0.75 against your 0.90 target, so the seam doesn't meet the target yet. That figure is from one run of the full set, and the run's last output line was `0.7500`.

The command is the first line of `evals/action_items/command.txt`: `python evals/action_items/run.py`. Run it from the repo root. It prints a PASS or FAIL line for each case, then the cost, then the score as the last line. The set is in `evals/action_items/run.py`.

The 36 cases are in two groups:
- **Live cases (25):** these call Haiku 5.5 with no tools, one call per case. They cover the free parts of the charter:
  - **Dates:** relative dates ("by Friday", "next Wednesday", end of month), a year boundary, and a deadline with no date given.
  - **Owners:** a missing owner, an owner who wasn't at the meeting, and two owners.
  - **What counts as an item:** decisions, opinions, things already done, and a mixed set.
  - **Other:** Italian notes, a conditional item, and the other checks that go with these.
- **Code cases (11):** these use a canned model answer and cost nothing. They check the charter's fixed rules:
  - **Task text and duplicates:** cutting a long task at a whole word, and listing the same task once regardless of case and spacing.
  - **Order and format:** dated items sorted first, `NONE`, and skipping malformed lines.
  - **Blanks:** items with no owner or no date are kept.
  - **Model calls:** empty notes don't call the model, and there is one call per set.
  - **Gaps the charter marks "not yet in code":** no cap on items, an owner who wasn't at the meeting, and a rejected date looking different from no date.

Cases that fail in this run:
- **Three charter gaps in the code.** The seam caps the list at 10 items (two cases), turns an owner who wasn't at the meeting into `None` (two cases), and sets a rejected past due date to `None`, so it looks like no date was given (one case). These need code changes.
- **Haiku's answer format sometimes breaks.** In this run it wrote prose instead of `task | owner | due` for `explicit_date`, and added commentary for `next_wednesday`. It also gave `year_boundary` a due date that didn't match, so the date was dropped. Two of these also failed on my first run, but a re-run of `next_wednesday` and `year_boundary` produced different output each time, so the exact set of failures will vary between runs. One run is a noisy reading.

I didn't change the cases to make them pass.

I spent about $0.02 of the $2, and a full run costs about $0.01.