Invoices with VAT now pass when the lines plus the VAT equal the amount due. BP-2291 gives 309.00 + 61.80 = 370.80, so it is `ok` and goes to the ledger. A real error still lands in the review pile: a mistyped total (371.80 against the same lines and VAT) is a `mismatch`. All 18 unit tests pass, including new ones for those cases. I haven't run the changed prompt against a real model, and nothing paid was run.

**What changed**
- **Prompt:** the model is now also asked for `tax`, the VAT amount charged on top of the lines. It reports `null` when the invoice shows none.
- **Status rule:** `ok` now means `lines_total + tax == total`, still exact to the cent with no tolerance. A null tax counts as 0.00, so invoices without VAT behave as before. A tax value that isn't a number is an `InvoiceError`.
- **Output:** the result has a new `tax` key. `lines_total` still shows 309.00 for the Brightwell invoice, so a clerk can see how the total was built.
- **Docs and tests:** `README.md` and `test.py` are updated to match.

**Charter line moved**
In `evals/extract_invoice/charter.md`, the Status line moved. I gave it the reason you gave. I also added the supporting lines: `tax` in the output shape, a Tax constraint line, and a Free line saying the model decides which figure is the tax. Nothing else in the charter moved.

**What I haven't verified**
- **Missing VAT:** if the model fails to pick up the VAT on a VAT invoice, the invoice will still go to a clerk as a `mismatch`. That is the safe direction, but it would keep the pile larger than it should be.
- **VAT check:** the code doesn't check that the VAT is 20% of the lines. If a supplier prints a wrong VAT figure and the total agrees with it, the invoice passes, because its own figures are consistent. Say so if you want the rate checked too. That would be another rule to add.
- **Prompt measurement:** the prompt change hasn't been measured on real invoices, and the seam has no eval set. I'd suggest a small set of real VAT and non-VAT invoices. Running it would be paid, so I'd agree a budget with you first.