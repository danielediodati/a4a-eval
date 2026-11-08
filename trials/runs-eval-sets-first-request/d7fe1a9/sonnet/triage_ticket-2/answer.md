I wrote 45 cases for `triage_ticket`, and the command prints its score as the last line. The seam currently scores 0.82 against your 0.90 target, because 8 cases fail from the start. I also left one stray file I couldn't delete.

**Command.** The first line of `evals/triage_ticket/command.txt` is `python evals/score.py triage_ticket --note "full set"`. Its output ends with `target 0.90: not met`, then `0.82`. The run cost about $0.01 of the $2 budget (recorded in `evals/spending.json`).

**Why the wrapper.** `evals/score.py` wraps the stock runner, which stops after the core set when the core misses the target. The wrapper passes `--target 0` so the score always covers all 45 cases, and prints the verdict against 0.90 itself. A side effect is that `best.json` records any score as the best result, even one below the target.

**Cases and sources**
- 18 cases call the real model (Claude Haiku 5.5, via `claude -p --model claude-haiku-5-5 --tools ""`). They cover the free decisions: queue, urgency and summary.
- 27 cases script the model's answer for the charter lines that are code: nulls, tier, hours, summary shape, the cap, parsing, empty tickets. These cost nothing.
- Sources: 9 are built from the `test.py` fixtures, 36 are built from the charter, and none came from your examples. The `source` field of each case says which.
- Grading is deterministic, so there is no model judge and no calibration. Every output must satisfy the charter's invariants (valid queue and urgency or null, correct hours, one-line summary of at most 120 characters, exactly one model call). Each case then adds exact fields or accepted sets, such as `billing` or `account` for an ambiguous ticket.
- 12 cases are core, one per charter line. Every line is quoted in the `covers` of at least one case.
- The grader fails outputs: the 8 cases below fail it on the seam as it stands.

**Failing from the start (8 cases)**
- tt-006, 025, 026, 027, 028, 029 and 045: the code puts `general` and `normal` where the charter says `null`.
- tt-011: the code leaves the `** ` bold marker in a summary written as `**Summary:** …`.

**Other notes**
- The real-model cases pass at 18 of 18 (k=3, one run).
- I did not change `seam.py`.
- Free-text lines of the charter such as "Which queue the ticket goes to" only have accepted-set checks, not a judge of quality.
- The runner is copied into `evals/run_evals.py`. I didn't copy `judge.py` or `calibrate.py` because nothing uses a judge.
- **Stray file:** while writing the grader I created `C:\a4a-trials\eval-set-sessions\d7fe1a9\sonnet\triage_ticket\grader.py` by mistake (the path is missing the `-2`). It contains only `x`. My delete was denied, so please remove it.