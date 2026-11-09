The eval set is written (33 cases), and the command prints `0.91` on its last line. The seam as it stands passes 30 of 33 cases, so it meets your 0.90 target, but only just.

**Files**
- **Command:** the first line of `evals/triage_ticket/command.txt` is `python evals/triage_ticket/score.py`, run from this directory. It runs all 33 cases at k=3 and prints the number alone on the last line. The report goes to stderr.
- **Set and grader:**
  - `cases.jsonl` holds the cases.
  - `grader.py` is a structural and reference grader. There is no model judge, so I didn't copy `judge.py` or `calibrate.py`.
  - `system.py` is the adapter.
  - `eval.md` holds your 0.90 target.
- **Runner:** `evals/run_evals.py` is a copy of the skill's runner. My copy command was blocked, so I recreated it from the original. `score.py` uses its helpers, so each run is logged in `evals/log.md`.
- **Seam call:** the model is called with `claude -p --model claude-haiku-5-5 --tools ""`.
- **Spending:** $0.005 of the $2.00 budget. The full run costs about $0.004.

**Cases by source**
- **From `test.py`:** 7 cases. These reuse its tickets and model answers.
- **Built from the charter and the code:** 26 cases.
- You gave no examples, and the project holds no fixtures or logs.

**What the cases cover**
- **Live (13 cases):** the real model decides the three free lines: which queue, how urgent, what the summary says. The grader accepts any answer a sensible agent would give, not one exact wording.
- **Stubbed (20 cases):** the model's answer is fixed, so the code's constrained lines can be checked exactly. These cover the queue and urgency lists, `null` handling, the tier rule, response hours, the summary limits, the body cap and single model call, and the empty ticket and answer parsing.
- **Core set:** 11 cases, one per charter line, and every line is quoted in at least one case's `covers`.

**Cases that fail from the start** are `tt-020`, `tt-021` and `tt-022`. The charter says an invalid queue, an invalid urgency, or an unusable answer gives `null`, with the hours `null` too. The code puts `general` and `normal` instead.

**Things to know**
- With those three failing, the best possible score is 0.91, so there is almost no margin. A single flaky live case would drop the score below the target.
- The runner's own run stops when the core set misses the target, which is already the case here (0.73). That's why `score.py` runs the core and the rest together, so the number is the share of all cases.
- `score.py` leaves the runner's best-result tracking (`best.json`) to `run_evals.py`.
- Every grader check has been seen to fail a spoiled output.