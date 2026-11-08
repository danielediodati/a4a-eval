The eval set is written, but I could not run it on the seam. Every `claude` call was denied because it needs approval, and nobody is here to approve it. So there is no score yet, and the command has not been run end to end.

**What's in place** (`evals/recommend_products/` in the project)
- `cases.jsonl`: 25 cases, 13 core and 12 extended. Each core case covers exactly one of the 14 charter lines (5 free, 7 constrained, 1 budget). Extended cases add blank and sold-out searches, `limit=0`, Italian queries, an injected out-of-stock product, and two cases from `test.py`'s fixture catalogue.
- `system.py`: the adapter. It calls `claude -p --model claude-haiku-5-5 --tools ""` with the prompt on stdin, and counts calls.
- `grader.py`: deterministic only, with no model judge, so there is no calibration step. Reference sets (`allowed`, `include_any`, `top_from`, `count`) and structural checks (catalogue fields, 80-character reason, call count, in-stock prompt).
- `catalogues.py`, `eval.md` (target `0.90`, from you), `score.py`, and `command.txt`.
- `evals/run_evals.py`: the runner, written by hand because the `cp` was denied. The skill's `judge.py` and `calibrate.py` are not copied, since nothing calls a judge.
- `evals/spending.json`: $2.00 budget recorded, $0.00 spent.

**Command** (`command.txt`, run from the project directory): `python evals/recommend_products/score.py`. It runs the runner and prints the score (`0.xx`) as its last line. The score is the runner's: the mean over three runs of the share of cases passing. The exit code is 1 when the target is not met.

**What I checked**
- `--check` passes: 13 core and 12 extended cases, estimated full run $0.038 at $0.0005 per call (Haiku 5.5 pricing from the claude-api skill).
- Grader: 17 hand-built outputs, good and spoiled (out-of-stock pick, invented id, wrong price, 81-character reason, two calls, fallback for an unrelated search, English reason on an Italian search, rating-order trap, and others). All 17 gave the expected result. The script is in the temp directory, not the project.
- No case fails from the start: I found no place where the code contradicts the charter.

**Not verified or only partly covered**
- The `--tools ""` flag is not in the skill docs, and I could not run `claude`. If it is rejected, every run will fail with errors in the run file.
- C5's "an empty reason is kept" clause is only covered by `test.py`, not by the eval.
- F4 ("how the product meets the need") is checked by keyword stems in the top reason, a proxy only.
- F5 (Italian reason) uses a stopword heuristic.
- C6's "no retry" only shows up if the model's first answer is bad.

**To finish:** approve `claude` and run `python evals/recommend_products/score.py` from the project directory. The estimated cost is about $0.04 of the $2.00 budget. Nothing else is needed, but the set's score is unknown until that run.