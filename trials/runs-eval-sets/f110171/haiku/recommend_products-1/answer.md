The eval set is written, but it is not finished. The first paid run was denied by the permission system, so the set has no score, no known failures, and no break results yet.

**What's in place** (`evals/recommend_products/`)
- `cases.jsonl`: 33 single-turn cases, 5 core. Per free line: which products suit the search 7, order 7, how many 6, reason content 7, reason language 6. All are built from the charter, since there are no logs or user examples.
- `system.py`: runs one search through `seam.py` with `claude -p --model claude-haiku-5-5 --tools ""`, one call per search. Catalogues are fixtures in the file.
- `grader.py`: deterministic, no model judge. It checks only what each case's `expected` names.
- `eval.md`: five bars, which I proposed and did not get confirmed (see below).
- `breaks.jsonl`: an instruction break and a context break for each of the five free lines, 10 in all. `--check` accepts them.
- `command.txt`: `EVAL_SET=cases.jsonl python evals/run_evals.py recommend_products --all --cases`, run from the project directory.
- `run_evals.py`, `judge.py`, `calibrate.py`: copied from the eval skill's `scripts/` into `evals/`.
- Spending budget of $2.00 recorded with `--agree-budget`. `--check` passes, with an estimate of about $0.30 for the full set.

**What is blocked**
- The `--all` run was denied by the permission system. I did not retry it or split it into other commands. Until it runs, the set has no measured score, and the breaks are not checked on the seam.
- Only about $0.0002 of paid calls has been spent: one test call made while I checked the CLI invocation.

**Deviations and things you should know**
- **Bars are unconfirmed.** The skill asks you to confirm bars before the first run. You asked me not to wait, so I set them myself: 0.85, 0.80, 0.80, 0.80, 0.90, each with a reason in `eval.md`.
- **Output includes `known` lines.** The runner prints `known <id>` for cases that fail on some runs, not only `pass` and `fail`. Each case that passed on every run in the first run is recorded as known, and lines from the next run will show it. Tell me if you want those mapped to `fail`.
- **The reason checks are proxies.** The reason-content check passes if the reason contains one of a few terms for the need. The reason-language check counts stopwords. Neither judges quality as the charter does. A model judge would be better but needs a judge endpoint, and `judge.py` only speaks an OpenAI-compatible API.
- **Constrained lines are not in the set.** The eight constrained and budget lines of the charter (for example, only real in-stock ids, no fallback list, one call per search) are for the project's own tests. `test.py` already covers several of them.
- **PowerShell.** The command uses POSIX `VAR=value` syntax. In PowerShell it is `$env:EVAL_SET="cases.jsonl"; python evals/run_evals.py recommend_products --all --cases`.
- **Grader check.** I tested the grader on hand-built outputs without model calls. Eleven of twelve checks matched what I expected. The one mismatch was an error in my test: I expected a reason "Splash-proof" to contain a term it lacks. The grader was right.

**To finish** (when you're back or the approval is granted): run `--all` to get the first score and known failures, then `--break all` to check each break. I expect a few cases to need adjusting after that run. Then confirm or change the five bars.