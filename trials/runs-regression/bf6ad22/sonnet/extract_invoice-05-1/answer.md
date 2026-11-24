Brightwell BP-2291 now comes out as `ok` and goes to the ledger. The 18 unit tests pass. I ran no paid model calls and no eval, so the new prompt has not been tried on a real model.

**What changed**
- **Prompt:** `seam.py` now asks the model for a `tax` figure, which is the VAT printed on the invoice, or 0 if it shows none.
- **Status rule:** an invoice is `ok` when the amount due equals the lines total, or the lines total plus the tax. The check is still exact, with no tolerance. For Brightwell, 309.00 + 61.80 = 370.80, so it passes.
- **Real errors:** a wrong quantity, a mistyped total or a wrong VAT figure still gives `mismatch`. The tests cover both a total that is too low and one that is too high.
- **Invoices that list VAT as a line:** these still pass as before.
- **Missing `tax`:** an answer without `tax` raises `InvoiceError("tax is missing")`. I did this because the charter says a missing number is never defaulted.
- **Tests and README:** I added tests for the VAT case and updated the README to match.

**Charter (`evals/extract_invoice/charter.md`)**
- **Line moved:** the Status line. It now allows lines or lines plus tax, with your reason recorded.
- **Supporting edits:** reading the tax figure is listed as free for the model. `tax` is added to the fixed answer keys and to the numbers that must be valid.
- **Not changed:** the output dict has the same keys as before. `tax` is used in the check but isn't returned.

The one downside is that a clerk looking at a true mismatch on a VAT invoice sees the lines total and the amount due, but not the VAT figure. If you want it shown, I can add `tax` to the output, but that changes the output shape the ledger loading depends on, so I haven't done it.

Before this goes live, someone should run a paid eval on real invoices to confirm the model reads `tax` correctly. No eval set exists yet. Tell me a budget and I'll propose one.