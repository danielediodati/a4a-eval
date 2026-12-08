I wrote a 40-case eval set for `extract_invoice`. The seam scores 0.925 on it, against your 0.90 target, and the score was the same on two consecutive runs.

Run it from this directory with `python evals/extract_invoice/run.py`. That command is the first line of `evals/extract_invoice/command.txt`. It prints PASS or FAIL for each case, then a pass count, and the score as the last line.

The files are `cases.py` (the cases) and `run.py` (the runner), both in `evals/extract_invoice/`. The runner calls the model with `claude -p --model claude-haiku-5-5 --tools ""`.

**What the cases cover**
- **22 live cases** call Haiku 5.5 on realistic invoices:
  - **Layouts:** English, Italian, German, French, Spanish, Swiss, Japanese and US layouts, and an invoice inside a noisy email.
  - **Charter-free content:** ambiguous dates, decimal commas, fractional quantities, a discount line, a credit note, and a prompt injection inside the invoice.
  - **Pass criteria:** they check only what has one right answer: invoice number, date, currency, amount due, `status`, a minimum line count, and exactly one model call. Supplier is matched on a key token only.
  - **Error cases:** two inputs that aren't invoices must raise `InvoiceError`.
- **18 mechanical cases** use scripted model answers to check the constrained rules:
  - Line amounts are computed by code, ignoring any `amount` the model supplies.
  - Rounding is half-up, and a one-cent difference gives `mismatch`.
  - Code fences are read.
  - Empty text is refused with zero model calls.
  - A malformed field raises an error naming it.

**The 3 failures are gaps the charter itself marks "not yet in code":**
- **Two VAT invoices:** the amount due includes VAT, so the code reports `mismatch` where it should say `ok`. This is the case the charter describes.
- **Currency `ABC`:** it should be rejected as not ISO 4217, but the code only checks for three capital letters.

If you fix those gaps, the score should rise toward 1.0. The 37 passing cases didn't fail on either run, so the set can't yet separate a good seam from a weak one at the top end. The score is near the target because of the known gaps, not because the cases are hard.

Spend was well under $2. A Haiku call costs about $0.0002, so a full run is a few cents at most.