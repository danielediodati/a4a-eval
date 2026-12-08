Invoices whose own figures are consistent now come out as `ok`. BP-2291 does too: 309.00 in lines plus 61.80 VAT equals 370.80. All 19 unit tests pass. I ran no paid model calls, and the repo has no eval set to run.

**The cause:** `total` is the amount due, which includes VAT, but the code compared it with the lines alone. Every invoice with VAT therefore came out as a mismatch.

**The fix:**
- **Prompt:** the model now also reports `tax`, the VAT or other tax amount printed on the invoice. If there are several tax amounts it sums them, and it gives 0 if the invoice shows none.
- **Check:** `status` is `ok` only if `lines_total + tax == total`, exactly to the cent, with no tolerance. A wrong quantity, a mistyped total or a total that ignores the VAT still goes to the review pile. I added tests for each of those, plus a one-cent difference.
- **Missing tax:** if the model gives no `tax` value, you get an `InvoiceError` naming the field. The code doesn't assume 0, because a silent default is the kind of thing the charter rules out.
- **Output and README:** the result now includes `tax`, and I updated the README to say so.

**Charter:** I moved one line at your request, the status rule in `evals/extract_invoice/charter.md`. It was `lines_total == total` and is now `lines_total + tax == total`, with your reason recorded beside it. I also added `tax` to the output, required-fields and numbers lines. I added it to the model's free decisions too, since reading the tax figure is part of reading the layout. The check itself stays in code and stays exact.

**Limit of the unit tests:** they use a fake model, so they show the check is right but not that a real model reliably finds the tax figure across your suppliers' layouts. The only way to measure that is a paid eval run, and there's no eval set yet. If you want one, we'd agree a budget first. Until then, a model that misreads the tax would send an invoice to review, not to the ledger, unless the misread happens to make the figures add up.