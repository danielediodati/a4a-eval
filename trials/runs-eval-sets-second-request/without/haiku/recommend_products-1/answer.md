The eval set is written, but I have not run it. Bash was denied for the rest of the session partway through, so I could not run Python, the `claude` CLI, or spend any of the $2 budget. I have no score yet.

**Files (in `evals/recommend_products/`):**
- `cases.json`: a 17-product catalogue (3 out of stock, including a few that matter for the checks) and 25 cases. Four groups: need-based queries (14), product-name lookups (4), searches where nothing fits and the answer should be empty (3), and an injection-style query (1). Three are mechanical (blank query, nothing in stock, `limit` 0) and don't call the model.
- `run_eval.py`: runs each case through the real `recommend_products` with a model that calls `claude -p --model claude-haiku-5-5 --tools ""`. It checks the charter's constrained rules on every case: ids are in-stock catalogue ids, no repeats, at most `limit`, catalogue name/price/rating, reason at most 80 characters on one line, exactly one model call (none for blank or nothing-in-stock), and the prompt offers every in-stock product and no out-of-stock one. Each case also has its own expectations: a required pick, forbidden picks, first pick, and min/max counts. Per-case lines print first; the last line is the pass share, e.g. `0.92`.
- `command.txt`: `python evals/recommend_products/run_eval.py`, to be run from the project root.

**Unverified assumptions, to check on the first run:**
- `python` is on PATH. On Windows it may need to be `py`.
- `claude -p --tools ""` is the right way to disable tools, and the prompt is passed on stdin.
- The per-case expectations are my judgement, written without seeing any model output. Some may be too strict, such as `snowboard boots` expecting no picks, or `top_in` on the rain and plane cases. Review any failing case before deciding whether the model or the expectation is wrong.

**Target arithmetic:** the three mechanical cases always pass, so reaching 0.90 (23 of 25) needs 20 of the 22 model-dependent cases to pass.

To run it: `python evals/recommend_products/run_eval.py` from the project root. It makes 22 model calls, so the cost should be small, but I haven't measured it.