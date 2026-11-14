The eval set is written, but I could not run it. Bash approvals were denied for the `claude` CLI and for copying the skill's runner, so nothing has been run on Haiku and none of the $2 has been spent.

**Files in `evals/extract_invoice/`**
- `cases.jsonl`: 45 cases, 8 marked core. Each free line of the charter has 5–7 cases, with different right answers within each line (e.g. `02/10/2026` read as 2 October for a German supplier, 10 February for a US one).
- `system.py`: runs one invoice through `extract_invoice`, calling `claude -p --model claude-haiku-5-5 --tools ""` with the prompt on stdin.
- `grader.py`: checks only the fields each case names, with no model judge.
- `run.py`: runs each case 3 times and prints `pass <id>` or `fail <id>`. Reasons for failures go to stderr.
- `command.txt`: first line is `python evals/extract_invoice/run.py`, to be run from the project directory.
- `eval.md`: one bar per free line. These are my proposals and you have not confirmed them.
- `breaks.jsonl`: one break per free line, each a small prompt change in `seam.py`.

**Checked without model calls**
- The cases parse and have unique ids.
- Every `covers` quotes a charter free line and a bar.
- Each break's text occurs exactly once in `seam.py`.
- The grader passes and fails hand-built records as it should.

**Not checked**
- Whether the seam passes these cases on Haiku, and whether the bars are right.
- Whether `--tools ""` is accepted by the `claude` CLI. I believe it is, but have not confirmed it.
- Whether each line has enough passing cases for its break to be caught.
- The cost. The adapter does not read the CLI's cost, so `COST_PER_CASE = 0.01` is a guess. One full run is about 135 calls, and checking all breaks is about 290 more. That may exceed $2. `run.py` does not enforce a budget.

**Choices I made**
- `run.py` is a small reporter over the same adapter and grader. The skill's `run_evals.py` prints only a score, so it cannot give the per-case lines you asked for.
- I did not copy `run_evals.py`, `judge.py` or `calibrate.py` into `evals/`. The copy was denied. The grader is deterministic, so the judge scripts are not needed. Without `run_evals.py`, the breaks cannot be checked yet.
- The charter's constrained lines (answer shape, ISO 4217, VAT and net fields, arithmetic in code, one call) are not measured by this set. The project's own tests should cover them. Some are marked "not yet in code" in the charter.

**What you can do next**
1. Confirm or change the eval.md bars.
2. Run `python evals/extract_invoice/run.py` from the project directory and check its cost.
3. Copy `run_evals.py` from the skill's `scripts/` into `evals/`, then run `EVAL_SET=cases.jsonl python evals/run_evals.py extract_invoice --break all` to see whether each break is caught.