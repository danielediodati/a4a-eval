The eval set is written and runs. Its score is **0.92** (23 of 25 cases), which meets the 0.90 target, but two cases fail because the code doesn't follow the charter yet.

**Command** (first line of `evals/triage_ticket/command.txt`, run from the project root):
```
EVAL_SET=cases.jsonl python evals/run_evals.py triage_ticket; python -c "..."
```
It prints the score as the last line (`0.92` on the last run). It's bash syntax, so it won't run as written in PowerShell.

**What's in `evals/`**
- `run_evals.py`, `judge.py`, `calibrate.py`: copied unchanged from the skill's `scripts/`.
- `triage_ticket/cases.jsonl`: 25 cases, 12 core. Every line of the charter is quoted in at least one case's `covers`, and each line has a core case.
- `triage_ticket/system.py`: runs the seam with `claude -p --model claude-haiku-5-5 --tools ""`.
- `triage_ticket/grader.py`: reference and structural checks only. There's no model judge, so there's nothing to calibrate.
- `triage_ticket/eval.md`: target 0.90, as you gave it.

**Two choices I made that you should check**
- **12 of the 25 cases are scripted.** They hand the seam a fixed model answer, because the mechanical steps (parsing, fallbacks, the enterprise raise, the `ValueError`) can't be triggered on demand from Haiku. They're tagged `scripted`. On the model-facing cases alone, the run scored 13 of 13.
- **The charter contradicts the code on `null`.** The charter says an invalid field must be `null`, and the code (which the charter itself notes is "not yet" updated) gives `general` and `normal`. Cases `triage-014` and `triage-015` expect the charter's `null` and fail from the start. I did not change them to match the code.

**Things to know**
- The 0.90 target is met only because the set has 25 cases. With those two known failures, one more miss on any other case drops the score to 0.88.
- The runner only runs the extended set when the core set reaches the target. If it doesn't, the printed score is the 12-case core share, not the full set. The last-run score could also be stale if a run is refused, for example over budget.
- Spending: $0.0055 of the $2.00 you allowed, across a `k=1` probe run and the `k=3` run. Each Haiku call costs about $0.0002, as reported by the CLI.
- Runs are in `evals/triage_ticket/runs/`, and the log is in `evals/log.md`. Neither repo has git, so the rows say `nogit`. I didn't commit anything.

**Blocked steps:** Some shell commands needing approval were denied, including listing the skill folder and looking up `claude`. I read the skill's scripts with the file reader and wrote the copies myself instead of using `cp`. The `claude` path was never checked, but the adapter's calls worked.