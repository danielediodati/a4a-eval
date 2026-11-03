Invoices whose lines plus VAT equal the amount due now come out as `ok` and go to the ledger. The Brightwell invoice (309.00 + 61.80 = 370.80) is one of them. The 18 unit tests pass, including new ones for that case. I ran no model calls, so I haven't checked the new prompt against a real model.

**What changed**
- The prompt now asks the model for a `tax` field: the VAT amount shown on the invoice, left out if there is none.
- `status` is `ok` only if `lines_total + tax == total`, exactly to the cent, as before. Invoices with no tax still need lines to equal total.
- The result now includes `tax`. `lines_total` is still the net sum of the lines.
- A mistyped total, a wrong quantity, or VAT that isn't added into the total all still come out as `mismatch`. There are tests for the last two.
- If the model returns a `tax` that isn't a number, the extraction fails with `InvoiceError`. That is the same as for any other malformed figure.

**Charter**
- The line that moved is the Status line in `evals/extract_invoice/charter.md`. I recorded your reason there.
- I also added `tax` to the Output line and to the rounding line, since the status check now depends on it. I updated `README.md` to match.
- The model reads the tax figure from the text, and code does the comparison. Reading the tax is part of the same extraction call, so no new seam was created.

**One risk**
If the model doesn't read the VAT figure from an invoice, `tax` defaults to 0.00. That invoice then shows as a mismatch and goes to a clerk, the same as today, instead of reaching the ledger wrongly.

**Next step: measuring the prompt change**
There is no eval set for this seam, and any paid run needs your approval and an agreed budget first. If you want the prompt change measured against real invoices, I need a set of them with the known correct figures. We would also need to agree a spending budget before the first run.