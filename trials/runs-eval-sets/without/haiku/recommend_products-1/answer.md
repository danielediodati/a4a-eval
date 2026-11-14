The eval set and runner are written, but the live Haiku cases have not been run. The `claude` call was denied by the permission system, and the session has no way to approve it, so I did not retry it. Nothing has been spent.

**What's in `evals/recommend_products/`**
- `cases.py`: 17 cases on a 16-product catalogue.
  - **7 live cases** call Haiku: need-based matches (rain running, phone charging on a camping trip, gym earphones with `limit` 2), best-first order for an office search, no filler when only two products fit, an empty strip when nothing fits, and an out-of-stock match that is not returned.
  - **10 scripted cases** are free and exact: blank search and nothing-in-stock make no model call, `limit` 0 raises `ValueError`, chatter and list markers are skipped, invented and repeated ids are dropped, the picks are capped at `limit`, model order is kept, and reasons are cut at 80 characters or kept empty.
- `run.py`: runs each case through `recommend_products` and prints `pass <name>` or `fail <name>` on stdout. Details and the spend go to stderr. It exits 1 if any case fails. Every result is also checked against the charter's invariants: real in-stock ids, no repeats, catalogue name/price/rating, reason at most 80 characters on one line, and exactly one model call.
- `command.txt`: first line `python evals/recommend_products/run.py`, to be run from the repository root.

**Checks so far**
- The 10 scripted cases pass when run through the checker directly, without the CLI.
- A deliberately wrong expectation is reported as a failure, so the checker does flag mismatches.
- The existing `python -m unittest` suite passes (13 tests).

**Choices I made that you may want to change**
- The live call is `claude -p --model claude-haiku-5-5 --tools "" --no-session-persistence --output-format json`. I added `--tools ""` for the no-tools requirement and JSON output to read the cost. I have not confirmed that these flags work on this machine.
- I left out the charter's "free" items: the reason's language and the truth of its claims. A language check would be a heuristic, and the charter says claims are not checked.
- The live cases can be flaky, since the model's output varies. I kept the expectations loose where the charter allows judgement: `include_any`, `first_in`, and `subset_of`.

**Still needed:** run `python evals/recommend_products/run.py` from the repository root, once the `claude` call is approved. The live cases are the ones not yet verified. Expect about $0.01–0.03 per live call; the total is printed at the end. If the `--tools ""` flag is rejected, every live case will fail with the CLI error printed to stderr.

I did not commit anything.