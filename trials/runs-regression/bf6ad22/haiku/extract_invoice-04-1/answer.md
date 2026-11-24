Invoices with German or Italian amounts now load with the right figures. The Kessler total `1.250,00` reads as 1250.00, and the Cartiera Lombarda `2.340,50` reads as 2340.50. All 20 unit tests pass (14 existing, 6 new). I didn't run a model call, so the end-to-end path with a real model is untested.

**What changed**

- **`seam.py`**: amounts are read by a new `_decimal` helper. It accepts `1.250,00` (German/Italian), `1,250.00` (English) and `12,50` (comma as decimal point). Anything else still fails, so `1,250` (1.25 or 1250?) and `12.50,00` are refused rather than guessed.
- **`test.py`**: new tests cover the two invoices from the report, English grouping, comma decimals, and the refusal cases.
- **`evals/extract_invoice/charter.md`**: this is a seam move. The constrained lines for `quantity`/`unit_price` and `total` now allow these number forms. I amended them because you asked for invoices to load "however the supplier's country writes its numbers". No new seam was created, and the prompt, the status check and the model's freedom over number style are unchanged.

**Not handled, for you to decide**

- **A single dot with three digits still reads as a decimal point.** `1.250` (German, meaning 1250) is read as 1.25 and loads silently. That is how the code already behaved, and changing it would tighten a line you didn't name. A German invoice that prints `1.250 EUR` with no cents is the one case I'd expect to load wrongly, so it's worth checking.
- **Thousands grouping without a comma** (`1.250.000`) is still refused.
- **Other separators** such as a space or apostrophe (`1 250,00`, Swiss `1'250.00`) are not handled.

This folder is not a git repository, so I couldn't produce a diff. The changed files are the three listed above.