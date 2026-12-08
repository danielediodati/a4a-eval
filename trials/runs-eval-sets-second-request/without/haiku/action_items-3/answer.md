The eval set is written and the command runs, but the seam scores below the 0.90 target: 0.8438, 0.8438 and 0.9375 over three runs, so about 0.875 on average. I did not change `seam.py` or the cases to reach 0.90.

**Files** (in `evals/action_items/`)
- `cases.jsonl`: 32 cases, one per line. Each has notes, attendees, a meeting date, and the expected items (owner, due date, words the task must contain). They cover decisions, opinions and done items that must not become items; owners by full name, first name, lowercase and unassigned; relative and explicit dates; deadlines before the meeting and on the meeting day; ordering; duplicates; long tasks; numbered and bulleted lists; and blank notes, which must make no model call.
- `run.py`: calls `extract_action_items` with `claude -p --model claude-haiku-5-5 --tools ""` for each case, runs four cases at a time, and prints the failures. Its last stdout line is the score, the share of cases passing, rounded to four places.
- `command.txt`: first line `python evals/action_items/run.py`, to run from the project root.

**Results**
- Runs: 0.8438 (27/32), 0.8438 (27/32), 0.9375 (30/32).
- The failures are real misses, not wrong expectations. I checked the raw answers. Haiku often writes reasoning before the answer ("Tom Becker is the only person given a task…"), or writes the line in the wrong columns (`Tom Becker | Tom Becker | 2026-03-09`, `owner: Tom Becker | due: …`). The seam skips those lines, so the item is lost. Other misses: a deadline "in two weeks" left undated, a duplicate line, and a model that answered "Wait, I need to correct the format" mid-answer.
- A fix would go in the prompt (ask for the lines only) or in how the seam reads the answer. I did not make that change, since you asked for the eval, not a seam change.

**Excluded from the score:** the charter's "Not yet in code" gaps. Scoring them would measure known code gaps, not the model. They are: an owner who is not an attendee (the seam sets it to `None`); several owners; no cap on items (the seam keeps 10); and telling a rejected due date from a missing one (the seam sets both to `None`). Adding them would lower the score, and I can add them if you want them scored.

**Spend:** about $0.02 of the $2 allowance, from the probe and the runs. Each case has a $0.05 per-call cap.

**Choices I made**
- A case passes when the seam returns exactly the expected number of items, each expected item matches its owner and due date, and its task contains the expected words (case-insensitive). Items match in any order unless the case says `"ordered": true`.
- Every case must make exactly one model call, except the blank-notes case, which must make none.
- Each run makes one pass over all cases, so the score moves between runs; compare averages, not single runs.

Two shell commands were blocked by the permission check, so I used plain commands in their place.