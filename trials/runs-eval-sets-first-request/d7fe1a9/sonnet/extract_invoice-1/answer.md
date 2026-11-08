The eval set is written. It has 25 cases and scores 0.77 on the seam, below your 0.90 target. The command is `python evals/extract_invoice/score.py`, run from this directory, on the first line of `evals/extract_invoice/command.txt`. It runs every case 3 times and prints the score as the last line.

**Spending:** the two runs cost about $0.014 of your $2.00, at roughly $0.0003 per Haiku call.

**Cases:** 25 in all, 15 of them core, one per charter line. Of those, 10 are scripted-answer cases and none of the 25 is taken from an existing source.
- **Real Haiku calls:** 15 cases call Haiku 5.5.
- **Scripted answers:** 10 cases supply the model's answer, so they test the code's checks without a model call. They cover mechanical steps and bad shapes: a bad date, a missing field, no lines, a currency that doesn't exist, a code fence with a lowercase currency, and empty text.
- **Sources:** all 25 are built from the charter. You gave no examples, and the project holds no fixtures or logs.

**Charter lines covered:** all 15 charter lines are quoted in `covers`, 8 free and 7 constrained, each in one core case. Several have extra non-core cases.
- **Free:** supplier, number and layout; ambiguous dates (US month-first and Italian day-first); currency (unstated, `€`); delivery and discount lines with subtotal rows excluded; negative amounts (credit note, discount); fractional quantities with decimal commas; an empty line description; supplier name as written.
- **Constrained:** answer shape; ISO 4217; net, VAT and total as separate fields; code-computed amounts (a printed amount that is wrong, half-up rounding); lines against total to the cent; one call, no retry; the mechanical steps.

**Graders:** the grader is a deterministic comparison against the expected answer, plus a check that no case makes more than one model call. There is no model judge, so there is no calibration. I saw it fail outputs on 7 cases.

**Cases failing from the start:**
- **inv-016:** the code accepts any three capital letters, so a currency like `EUX` passes where the charter wants `InvoiceError`.
- **inv-017 and inv-018:** the code has no `net` and `vat` fields, and it checks the total against the lines only. I chose the key names `net`, `vat` and `total`, because the charter names the fields but not the keys.

**Real seam failures:**
- **inv-006 and inv-007:** Haiku drops the discount line, or reads credit-note signs wrongly, so the status comes out `mismatch`.
- **inv-008 and inv-021:** these fail on some runs only.

**Deviations from the usual setup:**
- **Runner:** my attempt to copy the standard `run_evals.py`, `judge.py` and `calibrate.py` into `evals/` was blocked, because no one was there to approve it. Instead, `score.py` runs and logs the set itself, with no core-first gating and no best-result tracking. If you want the standard runner, copy those three scripts into `evals/`.
- **Budget:** `score.py` does not enforce the budget; I tracked the spend by hand.
- **Target:** you gave 0.90, and it is written in `evals/extract_invoice/eval.md`.

Everything is in `evals/extract_invoice/`: `cases.jsonl`, `grader.py`, `system.py`, `score.py`, `eval.md`, `command.txt`, plus `runs/` and `evals/log.md`.