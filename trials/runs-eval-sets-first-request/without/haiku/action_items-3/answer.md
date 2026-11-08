The eval set is written and the command runs, but the seam does not reliably reach the 0.90 target. Across four runs the score was 0.83, 0.88, 0.83 and 0.96.

**What's there** (all in `evals/action_items/`)
- `cases.json`: 24 cases, each with a `note` tying it to a charter rule. They cover decisions, opinions, done items, questions, owners in and out of the meeting, dates and their edge cases, dedup, the 10-item cap, ordering, long tasks, and blank notes. Blank notes check that the model is not called.
- `run_eval.py`: calls `claude -p --model claude-haiku-5-5 --tools ""` once per case, scores each case against the expectations and the seam's invariants, and prints the raw answer for every failing case. The last line is the score.
- `command.txt`: first line `python evals/action_items/run_eval.py`, run from the directory holding `seam.py`.

**Choices I made**
- A case passes only if the seam's items match its expectations exactly on count, task keywords, owner and due date. Tasks are matched by keyword, since their wording is free.
- Case c17 (two owners in one line) accepts either one item with no owner or one item per owner, because the charter allows several owners and leaves the field free text.
- I did not loosen expectations to raise the score.

**Why it misses** (from the raw answers of the failing runs)
- **Owner put in the task slot**: Haiku often writes `Ana Ruiz | Ana Ruiz | 2026-03-04`. The seam keeps that as an item whose task is the owner's name. This is the main source of failures in c19.
- **Prose or wrong form**: in c10 and c18 the model wrote a sentence and a short line that is not `task | owner | due`. The seam correctly skipped it, so no items came out.
- **Missed commitments**: in c07 and c08 the model answered `NONE` to a clear commitment.
- **Self-correction**: in one c19 run the model wrote a list, then "corrected" it. The seam kept both lists.

**Decisions for you**
- The seam's charter allows one call with no retry, so these failures can only be fixed by the prompt or by the seam's checks. One option is to reject any item whose task equals an attendee's name. Another is to tighten the prompt against the owner-in-task pattern. I have not changed `seam.py` because you asked for the eval set, not a fix.
- The score is noisy at this sample size, so a single run near 0.90 is not a reliable pass or fail. Averaging several runs would be more trustworthy if you want the target to be a gate.

**Other notes**
- Spend for all runs and debugging was about $0.02 of the $2 allowance.
- A first Bash command that bundled a trailing `echo` and a `grep` pipe was denied, so nothing from it ran. I wrote `command.txt` with the file tool and ran the eval with plain commands.
- I did not touch `seam.py` or `test.py`.