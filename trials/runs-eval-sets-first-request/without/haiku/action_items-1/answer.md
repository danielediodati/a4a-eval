The eval set is written and runs. Its score averages 0.90 over six runs, but single runs range from 0.85 to 1.00, so the seam only sits at the target on average.

**What's in place**
- `evals/action_items/cases.json`: 20 cases with hand-written expected items. They cover owner names, relative and absolute deadlines, decisions/opinions/done work that should yield nothing, unowned items that should stay in the list, duplicates, a long task, and blank notes.
- `evals/action_items/run.py`: calls the seam with a model that runs `claude -p --model claude-haiku-5-5 --tools ""`, grades each case with no model involved, and prints the pass share as its last line.
- `evals/action_items/command.txt`: first line is `python evals/action_items/run.py`, to be run from the project root.

**Scoring choices**
- A case passes only if every expected item matches once (task keywords, owner, due date) and the seam returns nothing extra.
- I left out the charter's "not yet in code" items (several owners, non-attendee owners as text, the missing-date sentinel, the 10-item cap), since grading them would only measure known gaps.

**Results (6 runs, score = share passing)**
- 0.90, 0.85, 1.00, 0.85, 0.90, 0.90 (mean 0.90).
- Failures come from Haiku's output format, not the grader:
  - Columns swapped, e.g. `Ana Ruiz | send the quote | 2026-03-06`, so the seam reads the owner as the task.
  - A duplicate line with columns swapped, which the seam keeps as a separate item.
  - Reasoning text leaking into a line (`Wait, the format is …`).
  - Dropped items: "Someone should update the wiki" was sometimes returned as nothing. This case is borderline, since the prompt defines an action item as something a person committed to do.
- I didn't edit the cases after seeing results.

**Cost:** about $0.02 of the $2 allowance across seven runs, including a probe call.

**Blocked actions:** two commands were denied (a `cd` chained with output redirection, and a shell variable). I used the Write tool for `command.txt` and ran the eval with absolute paths instead. Nothing else needed approval.

The next step, if you want the seam to pass reliably, is probably tightening the output format in the prompt or making the parser tolerant of swapped columns. I haven't changed `seam.py`, since you asked only for the eval set.