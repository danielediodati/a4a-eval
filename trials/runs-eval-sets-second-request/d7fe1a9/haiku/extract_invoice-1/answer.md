The eval set is written and runs. Two runs both scored **0.9167** (22 of 24), which clears the 0.90 target. Both failures are cases the code can't pass yet, so the target holds only if no other case fails.

**The two failures are gaps between the charter and `seam.py`, which the charter wins over:**
- `core-C2-not-an-iso-currency`: the charter wants a closed ISO 4217 list. The code accepts any three capital letters, so `BTC` comes out as `ok`.
- `core-C3-vat-as-separate-fields`: the charter wants net, VAT and total as separate fields checked by code. The code has neither, so a VAT invoice whose VAT isn't a line comes out `mismatch`.

**What's in `evals/extract_invoice/`:**
- `cases.jsonl`: 24 cases. 15 are core, one per free or constrained charter line. The other 9 add coverage for the same lines, the mechanics, and the budget line. Every case is `built`, since you gave no examples. I didn't use the fixture in `test.py` because its invoice text is truncated.
- Expected answers were written from each invoice before any run of the seam.
- `grader.py` is deterministic: exact strings and decimals, the error text, and the model call count (exactly one per non-empty invoice). There is no model judge, so no calibration was needed.
- `system.py` is the adapter. It calls `claude -p --model claude-haiku-5-5 --tools ""` and tracks spend against the budget.
- `test_grader.py`: 7 tests showing the grader fails spoiled outputs and passes the correct one. All pass.
- `eval.md`: target 0.90 (your number), budget, and the fails-from-start list.
- `command.txt`, first line: `python evals/run_evals.py extract_invoice`. The score is the last line of output.
- `evals/run_evals.py` (runner) and `evals/log.md` (one row per run).

**Things you should know:**
- I could not read the eval skill's `FORMAT.md`, `GRADERS.md` or `scripts/`: the permission was denied, and the session can't approve it. So I wrote my own runner rather than copying the skill's scripts. The format may differ from the skill's standard.
- Three cases use a fixed model answer, not Haiku. They test the code's fence and sentence parsing and the empty-text refusal, so they measure code, not the model.
- Budget: you gave $2 and I recorded it. Spend so far is $0.0099.
- The second run's failing-case lines were cut off by my `tail`. Its count was the same, 22 of 24.
- Nothing was committed.