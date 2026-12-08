The eval set for `triage_ticket` is written, and it scores 0.88 on the seam as it is, below your 0.90 target. All the failures come from the code contradicting the charter. I checked that the seam's `seam.py` was put back after the breaks ran, and I read every failing case against the charter.

**To run it:** `python evals/score_triage_ticket.py` is the command, on the first line of `evals/triage_ticket/command.txt`. It runs every case on Haiku 5.5 and prints the score alone on the last line (`0.8846` on the last run). A small wrapper sets the `EVAL_SET` variable, so the command works in PowerShell and in bash.

**The set**
- **104 cases**, all built from the charter, since you gave no examples and the project holds no fixtures or logs.
- **88 use a fixed model answer** and cost nothing. The other 16 call Haiku and cover the three free lines: queue, urgency and summary.
- All 12 charter lines, including the budget, have at least 3 cases each. There are 12 core cases, one per line.
- Graders are deterministic, so there is no model judge and nothing to calibrate.

**Cases that fail because the code contradicts the charter (12)**
- An invalid or missing queue or urgency becomes `general` or `normal` instead of `null`. This accounts for 7 cases of the null-field line and 3 of the hours line (hours should be `null` when urgency is `null`).
- A subject with a line break is returned as a summary that spans two lines (`sum-11`).
- A numbered list marker such as `1. QUEUE: SHIPPING` isn't read (`mech-09`). I took "list markers" in the charter to include numbered ones, which is a judgement call.

**Breaks:** I wrote one small break per line, and each one fails at least 4 cases that pass every run on the seam as it is. That gives 12 of 12 lines held.

| Line | Break | Cases failed |
|---|---|---|
| queue (free) | queue fixed to `general` | 4 |
| urgency (free) | urgency fixed to `normal` | 4 |
| summary (free) | summary is the subject | 4 |
| queue in list | any value let through | 5 |
| urgency in list | any value let through | 5 |
| invalid is `null` | an invalid urgency also resets the queue | 5 |
| tier hidden | tier written into the prompt | 4 |
| hours | always 24 | 5 |
| summary shape | cap moved to 200 | 5 |
| one call | one retry on an invalid answer | 4 |
| mechanical steps | empty-ticket check dropped | 4 |
| budget | body no longer cut | 4 |

The null-field break failed only 2 cases at first, so I added 3 cases to that line and it now holds.

None of the passing cases was unsteady across runs.

**Spend:** $0.013 of the $2.00 budget. The budget is recorded in `evals/spending.json`. The set also needed the eval runner scripts, so I copied `run_evals.py`, `judge.py` and `calibrate.py` into `evals/`.