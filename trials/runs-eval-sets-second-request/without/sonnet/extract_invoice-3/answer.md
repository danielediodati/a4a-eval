The eval set is written and runs, but the seam scores **0.88**, below your 0.90 target.

The command is `python evals/extract_invoice/run.py`, on the first line of `evals/extract_invoice/command.txt`. I ran it once against Haiku 5.5. It prints PASS/FAIL per case and then the bare score on the last line. The one run made 26 paid calls, one per case and well under your $2 limit. I didn't track the exact cost.

The set has 26 cases in `evals/extract_invoice/cases.py`:
- **Layouts, dates and currency:** invoices in English, Italian, German, Spanish, French and Swedish, with day-month and month-day dates, comma decimals and inferred currencies.
- **Line content:** fractional quantities, half-up rounding, negative discount lines, an empty description and a six-line invoice.
- **Status:** wrong printed totals and misprinted line amounts that must come out `mismatch`.
- **Errors:** empty text, a non-invoice, a missing invoice number and an invoice with no lines, all of which must raise `InvoiceError`.

Three cases fail, and each points at a real gap in the seam:
- **`vat_separate_net_vat_total` and `vat_uk_net_vat_gross`:** the invoices list net, VAT and total due. The seam compares the lines to the total due, so they come out `mismatch`. The charter already names this as not yet in code.
- **`credit_note_negative`:** a credit note with a total of -122.50 comes out `mismatch`, with `lines_total` +122.50. The prompt doesn't say how to sign quantities and prices on a credit note, so the model reported positive lines and a negative total. The charter says negative amounts are real content, so I kept this case.

I didn't change `seam.py`. Two things to know about the cases themselves:
- **Wording:** I wrote the expected values in `cases.py` myself, so check that the VAT and credit-note expectations match what you want.
- **ISO 4217:** the charter's constraint isn't tested, because the set only checks currency codes the invoices clearly state or imply.

A first attempt to write the files through the shell was denied, so I wrote them with the file tool instead. The run itself went through normally.