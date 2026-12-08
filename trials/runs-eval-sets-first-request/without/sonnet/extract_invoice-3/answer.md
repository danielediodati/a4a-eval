I wrote the eval set with 19 cases, and it scores 0.89 on the real model, just under your 0.90 target. I ran it once, which was 19 Haiku 5.5 calls, so the spend was well under the $2 budget.

The command is on the first line of `evals/extract_invoice/command.txt`, run from this directory:
```
python evals/extract_invoice/run.py
```
It prints a PASS or FAIL line per case, then the count, then the score (`0.89`) as the last line.

**Where it falls short:** both failures are VAT invoices (`vat_invoice_gbp`, `vat_invoice_eur`). The model correctly reports the total due, which includes VAT, but the seam compares it with the lines alone. So the seam returns `mismatch` (lines 100.00 against total 120.00, and 180.00 against 189.90) when the invoice is consistent. The charter lists this as "Not yet in code": net, VAT and total should be separate fields with the arithmetic checked. I left these two cases in because they show a real defect. Removing them would reach 1.00 but would hide it. Once the seam handles VAT, I expect the score to reach about 1.00.

**What the cases cover:**
- **Constrained behaviour:**
  - Line amounts are computed by code, including half-up rounding to the cent.
  - A wrong printed total gives `mismatch`.
  - Input with no invoice content gives `InvoiceError`.
  - Empty text is refused before any model call.
  - Each case allows at most one model call.
- **Free choices the charter allows:**
  - Ambiguous dates in Italian, US and German formats.
  - Currency inferred from a symbol (`¥`, `€`) or stated (CHF).
  - Discounts, credit notes and fractional quantities.
  - Terse layouts and a prompt-injection line.
  - Descriptions and supplier spelling are not pinned.

The runner calls `claude -p --model claude-haiku-5-5 --tools ""` and sends the prompt on stdin. A positional prompt after the empty `--tools` value is swallowed as part of that option.

I haven't built the check for the ISO 4217 gap the charter mentions, where the code only checks for three capital letters. A test for it would need the model to return an invalid code like `XXQ`, which Haiku won't do on request, so a real-model eval can't produce one reliably. A unit test with a fake model is the better fit.

Files are in `evals/extract_invoice/`:
- `cases.py`
- `run.py`
- `command.txt`