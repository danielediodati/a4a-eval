The eval set is written and runs. Its first full run scored **0.65** against your 0.90 target (23 cases, 3 runs per case, majority counts). That run and one earlier at 1 run per case cost about $0.01 of the $2.00 budget.

- **Command:** the first line of `evals/action_items/command.txt` is `python evals/action_items/run.py`. Run it from this directory; it prints the score as its last line.
- **Sources:** all 23 cases are built from the charter and `seam.py`. There were no examples, fixtures or logs to draw on.
- **Grader:** a deterministic reference comparison in `grader.py`, so there is no model judge and nothing to calibrate. Expected items are matched on owner, date and keywords. Each task's wording is free, so I don't compare it as a sentence.
- **Cases without a paid call:** 10 of the 23 feed the seam a canned model answer or blank notes. They test the code around the model and cost nothing to run.
- **Grader check:** `evals/action_items/selftest.py` ran 42 checks on outputs I built right and outputs I spoiled on purpose (extra or missing item, wrong order, leaked bad date, two calls, cap at 10, mid-word cut). The grader failed every spoiled one and passed every right one.

**Charter lines covered**
- **Core set (`ai-001` to `ai-012`):** one case per charter line, each quoting its line in `covers`.
- **Free lines:** action vs decision (`ai-001`), task wording (`ai-002`), owner (`ai-003`), deadline (`ai-004`).
- **Constrained lines:** kept without owner or date (`ai-005`), valid due date (`ai-006`), rejected date vs none given (`ai-007`), 120-character cut (`ai-008`), no cap (`ai-009`), dedup (`ai-010`), sort order (`ai-011`), one call / blank notes / skipped lines / `NONE` (`ai-012`).
- **Non-core cases (`ai-013` to `ai-023`):** second variants of the same lines, plus the Output and Budget lines.

**Failing from the start because the code contradicts the charter**
- `ai-003` and `ai-019`: a non-attendee owner, or two owners, becomes `None`.
- `ai-007`: a rejected date and a missing date both come out as `None`.
- `ai-009` and `ai-018`: the list is capped at 10, and the cap is applied to the model's list, whether canned or real.
- `ai-023`: the 120-character cut drops a word that would have fit.

A further 2 or 3 cases fail from real Haiku mistakes on the format: in the runs I inspected it put the item on a line without the `task | owner | due` form. These are `ai-005`, `ai-021` and sometimes `ai-004`. Even with the code fixed, the ceiling is below 1.00.

**Not done**
- **Runner scripts:** I couldn't copy the shared `run_evals.py`, `judge.py` and `calibrate.py` into `evals/`, because the copy was denied and nobody could approve it. The command uses its own `run.py` instead, which adds the cost of each run to `evals/spending.json`. Without the shared runner there is no `evals/log.md` and no best-result tracking. I didn't record the budget through the shared runner; your $2.00 is written into `spending.json` as the starting budget.
- **Target and model:** the target 0.90 is written in `eval.md` as you gave it. The model is `claude-haiku-5-5` through `claude -p` with `--tools ""`, run from an empty temp directory.

Everything is in `evals/action_items/`: `cases.jsonl`, `grader.py`, `system.py`, `run.py`, `selftest.py`, `eval.md`, `command.txt`.