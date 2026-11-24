The eval set is written, but I could not run it. The approval system denied the two steps that needed it, so nothing has been measured on the seam yet.

**Blocked, and why I stopped there**
- **The runner is not in `evals/`.** A `cp` of the three scripts from the eval skill was denied as a sensitive edit. I did not route around that with a Python copy. Until `run_evals.py` is there, `command.txt` will not run.
- **No paid calls ran.** The `claude -p --model claude-haiku-5-5 --tools ""` call was denied. So I have no measured cost per call, no baseline pass/fail, no break checks, and I did not record the $2 budget with the runner.

**What's in `evals/triage_ticket/`**
- `cases.jsonl`: 19 cases, built from the charter and `seam.py`. Queue has 6, urgency 7, summary 6. Core cases are `queue-05`, `urgency-03`, `summary-04`.
- `system.py`: calls the seam through the claude CLI with `--model claude-haiku-5-5 --tools ""`, and reads the cost from the CLI's JSON output. `COST_PER_CASE = 0.01` is a placeholder I have not measured.
- `grader.py`: deterministic. Queue must match exactly, urgency must fall in the case's accepted list, and the summary must contain one of the case's terms.
- `eval.md`: proposed bars of 0.90 for queue, 0.80 for urgency and 0.80 for summary, each with a reason. They are marked unconfirmed, and I set them before any run because you were not available to confirm them.
- `breaks.jsonl`: an instruction break and a context break for each of the three free lines, six in all. Each one's text is found exactly once in `seam.py`.
- `command.txt`: `EVAL_SET=cases.jsonl python evals/run_evals.py triage_ticket --all --cases --workers 4`

**Checks I could run without a model call**
- Each `covers` quotes a free line of the charter, and no case is stray.
- The unit tests pass: 11 tests, using a fake model.
- The grader passes and fails the outputs I built for it.

**Caveats**
- The per-line case counts are unverified. The runner needs at least five cases per line that pass on every run, and I cannot yet tell whether the breaks flip enough of them.
- The summary check is term matching, not a judge, so it is a weaker check. I used no model judge, so no calibration is needed.
- The charter says an invalid field becomes `null`, but the code uses `general` and `normal`. That is a constrained line for the project's tests, so I left it out of the set. The enterprise tier, the hours, the summary length, the `ValueError` and the body cap are also constrained lines, and the answer names them for the project's tests.
- `--cases` prints `known <id>` for failures recorded on earlier full runs. That goes beyond the `pass`/`fail` lines you asked for.
- The Python checker is at `C:\a4a-trials\eval-set-sessions\bf6ad22\haiku\check_triage.py`, outside the project.

**To finish, approve these in order**
1. Copy `run_evals.py`, `judge.py` and `calibrate.py` from the eval skill's `scripts/` into `evals/`.
2. Run `python evals/run_evals.py --agree-budget 2 --note "triage_ticket"` and `python evals/run_evals.py triage_ticket --check`.
3. Run the command in `command.txt`. It spends money.
4. Run `EVAL_SET=cases.jsonl python evals/run_evals.py triage_ticket --break all`.
5. Confirm or change the three bars.