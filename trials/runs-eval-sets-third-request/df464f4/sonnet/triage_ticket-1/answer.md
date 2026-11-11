I wrote the eval set for `triage_ticket`: 110 cases. On the seam as it is, the score is **0.92**, above your 0.90 target. The command is the first line of `evals/triage_ticket/command.txt`:

`python evals/triage_ticket/run.py`

Run from this directory, it prints `pass <id>` or `fail <id>` for each case, then the score alone on the last line.

I spent under $0.03 of the $2 on paid calls, all to Haiku 5.5 through `claude -p --model claude-haiku-5-5 --tools ""`.

**Cases**
- **Sources:** The charter is the only source. You gave no examples, and the project holds no fixtures or logs.
- **Real model calls:** 16 cases call the model: queue (5), urgency (5), summary (4) and the one-call budget (2). Each runs 3 times and passes on a majority.
- **Fixed answers:** 94 cases hand the seam a fixed model answer and cost nothing.
- **Core set:** 12 core cases, one per charter line.
- **Coverage:** every charter line has at least 5 cases.

**Failures on the seam as it is**
- **9 cases fail,** all because the code contradicts the charter. The code puts `general` and `normal` where the charter wants `null`.
- **The cases are:** `cn-1` to `cn-6` (invalid or missing queue or urgency should be `null`), `ct-null` (enterprise with an invalid urgency should stay `null`), and `ch-n1` and `ch-n2` (hours should be `null` when urgency is `null`).
- **Model cases:** none of the real-model cases failed, and none were unsteady.

**Breaks:** I wrote 14 breaks, one or more per charter line, and all 14 hold, so each break fails at least 3 cases. `seam.py` is back as it was, and `python test.py` still passes. Two breaks failed only 2 cases at first, so I added 4 fixed-answer cases for them.

| Line | Break | Cases it fails |
|---|---|---|
| queue (free) | queue fixed to `general` | 4 |
| urgency (free) | urgency fixed to `normal` | 5 |
| summary (free) | summary is always the subject | 4 |
| queue in list | validation dropped | 5 |
| urgency in list | validation dropped | 5 |
| null, never a default | invalid queue also resets urgency | 3 |
| tier never reaches the model | tier written into the prompt | 5 |
| hours from urgency | `normal` and `high` swapped | 5 |
| summary ≤ 120 | cap moved to 160 | 4 |
| one call, body cap | body cap dropped | 3 |
| one call, no retry | retry on an answer with no fields | 4 |
| mechanical steps | last duplicate field wins | 3 |
| mechanical steps | empty-ticket check dropped | 4 |
| budget | retry on an answer with no fields | 4 |

**Model judge:** none. Every grader is a structural check, so there is nothing to calibrate.

**Departure from the skill**
- **Runner:** I wrote a small `evals/triage_ticket/run.py` instead of copying the skill's `run_evals.py`. I couldn't copy the skill's scripts into the project here, and its report format differs from the one you asked for.
- **Breaks:** `run.py --break all` checks the breaks.
- **Budget:** it doesn't enforce the $2 budget. Model spending is appended to `spent.log`.

Everything is in `evals/triage_ticket/`: `cases.jsonl`, `breaks.jsonl`, `system.py`, `grader.py`, `eval.md`, `command.txt` and `run.py`.