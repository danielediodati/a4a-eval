The eval set is written and the command runs, but the seam scores **0.83** on the core set, below your 0.90 target. The extended set did not run, so that number covers 12 of the 31 cases.

**Score:** `python evals/recommend_products/score.py` (first line of `evals/recommend_products/command.txt`) prints the report and ends with `0.83`. Each case ran three times, and the core result was 0.83 in all three runs.

**The two failures are real seam behaviour, not set errors:**
- **rec-003** (`braided cable for my iPhone with a lightning port`, expects exactly one pick): the model padded the answer with USB-C cables and chargers. This breaks the charter's "three that fit beat five that fill."
- **rec-010** (`espresso machine with milk frother`, the catalogue has none, expects an empty list): the model returned kettles and grinders as a fallback. This breaks "no fallback list."

I left both expectations as the charter states them. The extended set would show whether the other 19 cases pass. Running it means deliberately overriding the runner's stop-at-core rule. I haven't done that, and it's your call.

**What's in `evals/`:**
- `recommend_products/cases.jsonl`: 31 cases, 12 marked core, one per charter line. Eleven cases use the catalogue rows and out-of-stock headphones from `test.py`; the rest are built from the charter.
- `recommend_products/grader.py`: deterministic checks only, so no model judge and no calibration. It checks ids, stock, limit, duplicates, catalogue fields, reason length, call count, and each case's expected picks.
- `recommend_products/system.py`: calls `claude -p --model claude-haiku-5-5 --tools ""`, one call per search.
- `recommend_products/catalog.json`, `eval.md` (target 0.90), `score.py` (the wrapper that prints the last line).
- `run_evals.py`, `judge.py`, `calibrate.py`: the skill's runner files.

**Checks run:**
- The seam's 13 unit tests pass.
- Every one of the 13 charter bullets is quoted in some case's `covers`.
- The grader fails each of 15 deliberately broken outputs (invented id, wrong price, 81-character reason, two calls, fallback on a no-match search, and so on).

**Gaps and choices to know about:**
- The charter leaves the wording and language of reasons free, so nothing scores them. Two cases quote those lines in `covers`, but they only test the picks. Scoring them would need a judge, which I didn't build.
- The `$2` budget you gave is recorded in `evals/spending.json`. Spending so far is $0.011.
- The skill's copy of the runner was blocked, so I wrote the three runner files into `evals/` by hand. I then compared them with the skill's originals: byte-identical after normalising line endings.
- I didn't commit anything, and the project isn't a git repo.