The eval set is written. The seam scores 0.88 on one run, below your 0.90 target. The command is on the first line of `evals/extract_invoice/command.txt`:

```
python evals/extract_invoice/score.py
```

It runs every case once on `claude -p --model claude-haiku-5-5` with no tools, and prints the score as the last line (for example `0.880`). Failing case ids are printed above that line. A full run costs about $0.01. I spent about $0.01 of your $2 in total, and the budget is recorded in `evals/spending.json`.

**The set**
- **Size and sources:** 25 cases, 15 of them core with one per charter line. One case (`inv-022`) comes from the project's `test.py` fixture, with the full text written from its `ANSWER`. The other 24 I built from the charter and `seam.py`. You gave no examples and the project has no logs.
- **Free lines:** the supplier, number and descriptions, ambiguous dates (US, Italian and UK), currency inferred from a `£`, a German invoice with no symbol and a Toronto one, delivery and discount lines, credit notes, fractional hours, an empty description, and the supplier name as written.
- **Constrained lines:**
  - **Shape:** a missing date, invoice number or total must raise `InvoiceError`.
  - **Currency:** an invalid ISO code (`UKP`) must be rejected or corrected to `GBP`.
  - **Net/VAT/total:** net, VAT and total as separate fields.
  - **Line amounts:** computed by code, including a printed amount that is wrong.
  - **Totals:** a one-cent mismatch must come out `mismatch`.
  - **Model calls:** one call even when the text isn't an invoice.
  - **Empty text:** refused before the model is called.
- **Grader:** reference comparison in `grader.py`, exact to the cent. It compares only the fields a case names, so free choices like a line's description stay free.
- **Grader check:** `python -I evals/extract_invoice/grader_selftest.py` passes every good output and fails every spoiled one, so each check has been seen to fail. It makes no paid calls.
- **No model judge:** none was needed, so there is no calibration.

**Failing at 0.88 (22 of 25 pass)**
- **`inv-011` and `inv-020` fail because the code contradicts the charter.** There are no separate net/VAT fields, and the total is the amount due, so a VAT invoice comes out `mismatch`. They will pass once the code does the arithmetic the charter describes.
- **`inv-009` is a real model failure.** The invoice has no date, and the model invented one (today's) instead of failing, so a made-up record would reach the ledger as `ok`.
- **`inv-010` passed only because the model corrected `UKP` to `GBP`.** The code's three-capital-letters check would let `UKP` through.

The score comes from a single run per case, so expect some noise from run to run.

I also copied the eval runner into `evals/run_evals.py` because the project had none. `evals/extract_invoice/score.py` is a small wrapper that uses it to run all cases, since the runner's own output doesn't end with the score. The target in `eval.md` is your 0.90.

Everything is in `evals/` and `evals/extract_invoice/`; the cases are in `cases.jsonl`. The first run is logged in `evals/log.md`.