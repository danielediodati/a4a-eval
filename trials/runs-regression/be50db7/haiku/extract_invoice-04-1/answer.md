Invoices with European number formats now load. `1.250,00` reads as 1250.00 and `2.340,50` as 2340.50. The unit tests pass (19, up from 14), but I haven't run the real model on the Kessler or Cartiera invoices, since that would be a paid call. The tests use the same strings the model would return.

**What changed**
- **`seam.py`**: amounts are parsed by the separators they contain. A comma decimal (`1.250,00`, `1 250,00`) or a dot decimal (`1,250.00`, `1'250.00`) is read, and so are multi-group whole amounts (`1.250.000`). An amount that could be read two ways, such as `1,250`, is still refused rather than guessed, so it goes to a clerk as before.
- **`test.py`**: new tests for the Kessler total, the Cartiera unit price, the other styles, and the refusals.
- **`evals/extract_invoice/charter.md`**: this is a seam move, so I amended the parse line for `quantity`, `unit_price` and `total` in the same change, with your reason. The model's freedom is unchanged: it still writes numbers as printed.
- **`README.md`**: one sentence on the accepted number styles.

No new seam was created, and no spending was needed. The change is deterministic code. This is not a git repo, so nothing is committed.

**Residual risk, not changed**
- A single dot followed by three digits, such as `1.250`, still reads as 1.25 when the model returns it as text. A German "1.250 EUR" written that way would load silently wrong. I left it because the existing test uses `0.335` and JSON numbers depend on that reading. The lines-versus-total check catches it only if the total disagrees. Tell me if you want that case refused as well.
- An amount with a currency suffix, such as `1.250,00 EUR`, is still refused.