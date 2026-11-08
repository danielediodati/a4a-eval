I wrote the eval set, 52 cases, and the command to run it. The command prints a score on its last line, but while the core set misses 0.90 that score is the core set's, not the whole set's. `command.txt` line 1 is `python evals/triage_ticket/score.py`.

**Current score:** the command printed `0.55` (core set, 6 of 11 pass). The extended set doesn't run when the core set is below 0.90. A one-off run of all 52 cases passed 40, about 0.77. All 12 failures are in the seam's code. None are live-model cases.

**Spending:** about $0.004 of the $2 budget. I recorded your $2 budget and 0.90 target as you gave them. I did not copy `judge.py` or `calibrate.py`, because no case uses a model judge.

**The cases**
- **Sources:** none came from your own examples, and the project holds no traces or logs.
  - 6 are adapted from `test.py`, with `null` where the old tests expect `general` or `normal`.
  - 46 I built from the charter and `seam.py`.
- **Two kinds:**
  - 18 live cases call Haiku 5.5 and test the free lines. They include distractor words, a non-English ticket, a forwarded email chain, an injected "answer urgent" instruction, a tier claim written in the body, and a subject like "Help!!". The grader accepts a stated range of answers, not one wording.
  - 34 code cases swap the model for a fake that returns a fixed string, so they test the seam's own code. They cost nothing and don't vary from run to run.
- **Core set:** 11 cases, one per charter line (the budget line is covered inside the cap case). Every charter line, free and constrained, is quoted in the `covers` of at least one case.
- **Grader:** it checks the charter's invariants on every output, then the case's expected values. I spoiled outputs on purpose (wrong queue, urgency too low, subject as summary, hours mismatch, summary over 120 characters or on two lines, tier visible in the prompt, two calls, tail past the cap sent) and the grader failed each one.

**Cases that fail from the start (the code contradicts the charter)**
- **Defaults instead of `null`:** the code writes `general` and `normal` where the model gave nothing valid. This fails `tt-020`, `tt-022`, `tt-023`, `tt-025`, `tt-026`, `tt-030` to `tt-034` and `tt-050`.
- **Hours when urgency is `null`:** the same default also gives hours of 24 instead of `null`.
- **Stray `**` in the summary:** the code leaves `** ` at the start of a summary when the model writes `**Summary:** …`. This fails `tt-080`, a core case. I read this as a charter violation because the charter says bold markers are read through. Drop that case if you disagree.

**Things to know**
- **The score:** `score.py` runs `evals/run_evals.py` and prints its report. Its last line is the score of the run it saved. Once the core set reaches 0.90 the extended set runs and that line is the whole-set score.
- **Easy live cases:** I ran the live cases once and Haiku passed all 18, so they mostly guard against regressions. The 0.90 target is mostly decided by whether the seam's code follows the charter.
- **Remaining budget:** `evals/spending.json` still carries the $2 budget minus what I spent, so later runs draw on what is left.

Everything is in `evals/triage_ticket/`: `cases.jsonl`, `eval.md`, `system.py`, `grader.py`, `score.py` and `command.txt`. The runner is `evals/run_evals.py`, and `evals/log.md` has the run row.