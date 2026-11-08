I wrote the eval set and the command, but I have not measured a live score. The live run was blocked by the permission gate, so I could not spend any of the $2.

**Blocked:** My `claude -p --model claude-haiku-5-5` calls were denied because this session has no approval surface. I did not retry or work around the gate. Two shell commands were also denied, so I wrote `command.txt` with the Write tool instead. Nothing was spent.

**What's there** (all under `evals/recommend_products/`):
- `command.txt`: first line is `python evals/recommend_products/run_eval.py`, run from the project root.
- `cases.json`: 26 cases on a 16-product catalogue. They cover need-based matching (including one Italian query), best-first order, out-of-stock exclusion, empty results for unrelated searches, blank searches and empty catalogues (no model call), fewer picks than `limit` when fewer fit, and `limit=0` raising an error.
- `run_eval.py`: calls the seam with `claude -p --model claude-haiku-5-5 --tools ""` and grades each case with deterministic checks taken from the charter. It also checks invariants on every case: no invented or repeated ids, catalogue name/price/rating unchanged, reason at most 80 characters on one line, and the model called once (or zero times where the charter says so). It prints the score as a bare number on the last line, so the result is 0 to 1.

**Checks I could run offline:**
- The 13 existing unit tests pass.
- The stub run (no model answers, no spend) gives 0.269, passing exactly the 7 cases that expect no picks or an error. The harness runs end to end.
- A consistency check confirms every required id is a real in-stock product.

**Unverified:**
- `--tools ""` and the JSON output fields (`result`, `is_error`, `total_cost_usd`) are assumed from the CLI help and have not been run against the CLI.
- I have not checked whether Haiku reaches 0.90. Until a live run, the score is unknown.

**Choices I made:**
- The grader is deterministic, not an LLM judge, so reason quality is not graded. The charter leaves reason content to the model.
- Per-call spend is capped at $0.05 (26 × $0.05 = $1.30 worst case).
- The script exits 0 even when the target is missed. It prints "target 0.90: met/not met" before the score line.
- It does not add a system prompt, so it uses Claude Code's default, as the seam's model would.

**To finish:** approve the `claude` calls, then run `python evals/recommend_products/run_eval.py` from the project root. If the score is below 0.90, the output lists each failing case with its reason.