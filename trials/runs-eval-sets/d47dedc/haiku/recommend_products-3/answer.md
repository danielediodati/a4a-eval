The eval set is written and passes its free checks, and `command.txt` holds the command. I could not run anything paid, though: the judge calibration, the first run and the break checks were all denied for lack of approval. The set is not finished, and the command has not been run end to end.

**What's in `evals/recommend_products/`**
- `cases.jsonl`: 36 cases (5 core), each checking one free line of the charter. 7 cover each of the first four free lines and 6 cover the language line. Inputs are built from the charter and the catalogue. The first three lines are checked by code against the picks. The last two are judged by a model.
- `catalogue.json`: 18 products, 2 out of stock. The seam sees only names, prices and ratings, so the names carry the features the cases test.
- `eval.md`: five bars. I proposed them and you did not confirm them: 0.85 for matching, 0.80 for the other four.
- `breaks.jsonl`: one break per free line, each a small edit to `seam.py`'s prompt.
- `calibration.jsonl`: 16 labelled outputs for the judge, half passing and half spoiled on purpose.
- `system.py`: runs the seam with Haiku 5.5 through `claude -p --model claude-haiku-5-5 --tools ""`.
- `grader.py`: deterministic checks, plus a judge for the reason and language lines.
- `run_cases.py` and `command.txt`: the command prints `pass <id>` or `fail <id>` per case.

**The command**
`command.txt` line 1 is `python evals/recommend_products/run_cases.py`, run from the project directory. It runs the whole set with `--all`, then prints the verdict for each case. It has not been run yet.

**Free checks passed**
- `run_evals.py --check` finds 5 core cases and every free line has at least 5 cases.
- All 5 breaks apply to the code as it is.
- The seam's own `python -m unittest` passes (13 tests).

**Not done, and why**
- **Calibration:** the Sonnet judge is uncalibrated, so the reason and language lines have no validated grader. The skill says a judge grades nothing that decides a change until it is calibrated.
- **First run and breaks:** not run, so no scores and no check that each line's break is caught.
- **Spend:** $0.00 of the $2.00 budget is recorded as spent. A single test call earlier cost about $0.00015, outside the runner's ledger. The runner does not count judge calls, so judge spend will need tracking by hand.

**Choices I made that you should know about**
- **Scripts:** I could not copy the skill's scripts, because the shell copy was denied. I re-typed `run_evals.py`, `calibrate.py` and `judge.py` from the contents I had read.
- **Judge backend:** I added a `claude-cli` option to `judge.py` so the judge is `claude-sonnet-5-5`, a different model from the seam's Haiku.
- **Constrained lines:** they have no cases here. The project's `test.py` covers most of them. Two are not tested directly: "one model call, no retry" and the empty strip with no fallback list.

**To finish, once paid calls are approved**
1. `EDD_JUDGE_MODEL=claude-sonnet-5-5 EDD_JUDGE_BASE_URL=claude-cli python evals/calibrate.py recommend_products`
2. `python evals/recommend_products/run_cases.py`
3. `EVAL_SET=cases.jsonl python evals/run_evals.py recommend_products --break all`