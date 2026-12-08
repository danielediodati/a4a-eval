The set is written, but it can't run yet. The runner scripts are missing from `evals/`, so `command.txt` will fail, and I have not run anything against the seam.

**What's blocked:** I tried to copy `run_evals.py`, `judge.py` and `calibrate.py` from the a4a eval skill's `scripts/` into `evals/`. The permission system refused the copy, and there is no approval surface to grant it. The skill says not to write a runner of my own in that case, so I stopped there. To unblock, copy those three files into `evals/`, or approve the copy and I'll do it.

**Written** (in `evals/triage_ticket/`):
- `cases.jsonl`: 24 cases, 8 per free line, all built from the charter or the `test.py` example. Core cases are `q-06` (billing, misleading subject), `u-08` (urgency, body only) and `s-08` (summary, body only).
- `system.py`: runs one ticket through `triage_ticket`, calling `claude -p --model claude-haiku-5-5 --tools ""` and reporting the cost of each call.
- `grader.py`: queue must match, urgency must be in an accepted list where two levels are defensible, and the summary must name the key facts. The summary check is keyword-based, so it checks that key facts appear, not their quality.
- `eval.md`: three bars, all **proposed, not confirmed**: queue 0.90, urgency 0.80, summary 0.80. You couldn't confirm them before the first run, so please check them. Any change after seeing results should be your decision.
- `breaks.jsonl`: an instruction break and a context break for each free line. The context break cuts the ticket body from the prompt. Not run yet.
- `command.txt`: `EVAL_SET=cases.jsonl python evals/run_evals.py triage_ticket --all --cases`. This is bash syntax; from PowerShell it needs `$env:EVAL_SET="cases.jsonl"` first.

**Spending:** one smoke-test call, about $0.0005. The runner's budget step is not done. Once the scripts are in place, run `python evals/run_evals.py --agree-budget 2.00 --note "triage_ticket"`, then the set. A full run is about 72 calls, and the break checks about 288, so well under $2 at the observed cost.

**Things to know:**
- The runner prints `known <id>` for any case that doesn't pass on every run. You asked for `pass`/`fail` only, so those lines will need a decision from you.
- Charter and code disagree on one constrained line: the charter says an invalid field is `null`, but the code falls back to `general`/`normal`, and `test.py` asserts that fallback. That is for the project's tests, not the set.
- Constrained lines for the project's own tests: queue and urgency values, enterprise raise, hours mapping, summary length and subject fallback, body cap, `ValueError` on empty tickets, and the parsing rules. The one-call budget is also there.
- The set does not yet meet the skill's finish test: the bars are unconfirmed, the breaks are unrun, and the runner has not checked the set.