The eval set for `recommend_products` is written, and the command runs it. The first run scored 0.95 against the 0.90 target, for about $0.03 of the $2 budget.

**Command:** `python evals/recommend_products/score.py`, run from the project root. It is on the first line of `evals/recommend_products/command.txt`. The runner's report prints first, and the bare score is the last line.

**What's in the set** (`evals/recommend_products/`):
- `cases.jsonl`: 32 cases. 12 are core, one per charter line, each covering only that line. The other 20 are extended. Four are project fixtures from `test.py`; 28 are built from the charter and a shop catalogue written for these cases. There are no user examples or traces yet.
- Every one of the 13 charter bullets is quoted verbatim in some case's `covers`. I checked this mechanically.
- `grader.py`: deterministic checks only. Every case is checked for real, in-stock, unique ids; `limit`; catalogue name, price and rating; a reason of at most 80 characters on one line; and the number of model calls. Each case adds its own expectations on count, required and forbidden products, and first pick.
- `system.py` runs the real `recommend_products` with the model called as `claude -p --model claude-haiku-5-5 --tools ""`. `catalogs.py` holds the catalogues.
- `eval.md`: target 0.90, the figure you gave.
- `check_grader.py`: 22 unit tests, all passing. They check that the grader fails each spoiled output, one point at a time.
- `score.py`: a thin wrapper that calls `evals/run_evals.py` and prints the score. The runner's own output doesn't end in a bare number, so the wrapper is needed.
- `evals/run_evals.py`, `judge.py`, `calibrate.py`: copied unchanged from the skill's `scripts/`.

**Result:** core set 0.92, extended set 0.95 (spread 0.94 to 0.97, three runs per case). The target is met. Two cases fail:
- `ext-dinosaur-toys`: for "dinosaur toys for toddlers", two of three runs picked the kids' headphones. The charter says unrelated products should give an empty strip, so this is a real miss by the seam.
- `core-count`: for "charger for my laptop", all three runs added USB-C cables alongside the charger. My expectation forbids cables, which is arguable. I have not changed it after seeing the result. If you judge cables fit a laptop charging search, the expectation should change.

No case fails from the start. I found no place where the code contradicts the charter.

**Gaps:**
- **Reason content is not graded.** The charter leaves what a reason says and its language free, and I used no model judge. So nothing checks whether a reason addresses the shopper's need. Two lines, "what each reason says" and "the language of the reason", are covered by cases but only structurally.
- **Three charter behaviours can't be forced through the model.** These are an empty reason being kept, list markers and chatter being skipped, and the seam's fallback when the model answers oddly. The unit tests in `test.py` cover them, not this set.
- **The score covers the extended set only when the core set reaches the target.** Below the target, the runner stops after the core set and the wrapper prints that core score.

**Choices I made:** I took the $2 budget as the paid limit for writing the set, and recorded it with `--agree-budget`. I used the runner's default of three runs per case. The project isn't a git repo, so log rows say `nogit`.

**Blocked actions:** the sandbox denied some Bash calls: listing the skill folder, a `find -exec`, and compound commands with `&&` or pipes. I didn't retry those. I read the skill files with the Read tool and ran the commands as single plain commands.