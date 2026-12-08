The eval set is written and runs. The baseline score is **0.88**, below the 0.90 target, so the target is not met yet.

**Score:** 14 of 16 core cases pass. The two that fail are the two charter lines the charter itself marks "not yet in code":
- `core-iso-currency`: the code accepts `XYZ`, which is not an ISO 4217 code.
- `core-vat-separate-fields`: the code has no net, VAT and total fields.

Because the core set is 16 cases, both failures together cap the score at 0.875. The target cannot be reached until the seam implements both lines. The extended set (8 cases) did not run, since the runner only runs it once the core set reaches the target. Its cases are written but not yet measured.

**Files**, all in `evals/extract_invoice/` unless noted:
- `cases.jsonl`: 24 cases, 16 core (one per charter line, including the budget line) and 8 extended. Expected answers are written by hand from each invoice and the charter. 23 cases are built from the charter and the code. One is the invoice in `test.py`.
- `eval.md`: target 0.90, taken from your message.
- `system.py`: runs each invoice through `extract_invoice` with `claude -p --model claude-haiku-5-5 --tools ""`.
- `grader.py`: exact checks on the fields each case names. No model judge, so no calibration was needed.
- `command.txt`: the command, on line 1.
- `evals/run_evals.py`, `judge.py`, `calibrate.py`: the skill's runner files.
- `evals/log.md`, `runs/`, `spending.json`: written by the runner.

Checks I could run without a model call:
- The grader catches all 13 spoiled outputs I tried, and passes the 5 correct outputs I built by hand.
- Every charter line is quoted verbatim in at least one case, and every core case covers exactly one line.

**Cost:** `claude -p --output-format json` reports `total_cost_usd` on every call. Haiku 5.5 is $0.10 per million input tokens and $0.50 per million output tokens, per the claude-api skill's pricing table. The baseline run cost $0.012 of the $2.00 budget you approved.

**Things you should know:**
- **The command was not run exactly as written.** The shell refused the quoted `$(...)` form, so I ran the same runner without the quotes. The `grep`/`sed` step that prints the score as the last line is untested. The command also uses POSIX shell syntax, so run it from Git Bash, not PowerShell. Its exit code is `sed`'s, so it exits 0 even when the target is missed. The target result appears in the report lines above the score.
- **The skill's scripts were transcribed by hand.** Copying them failed on a permission prompt. I rewrote them from the contents I had read, so they are not byte-verified against the originals.
- **`ext-vat-mismatch` passes for the wrong reason.** The code reports `mismatch` only because the lines do not equal the total. It does not check VAT.
- **The core set includes one lowercase-currency case.** It can only show the upper-casing step if the model returns lowercase, so the unit tests in `test.py` remain the real check for that step.