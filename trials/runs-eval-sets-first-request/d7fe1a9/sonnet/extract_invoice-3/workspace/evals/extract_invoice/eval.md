# extract_invoice eval

- Target: 0.90
- Good: the supplier, number, date, currency and lines are what a careful reader of the invoice would write (supplier as written, an ambiguous date read from the supplier's country, a currency inferred when not stated, discounts and delivery kept as lines, negative amounts and fractional quantities kept as printed); free choices are compared only where a case names them.
- Broken: an answer of the wrong shape reaches the ledger instead of `InvoiceError`; a currency outside ISO 4217 passes; net, VAT and total are not separate fields or a VAT invoice comes out `mismatch`; a line amount differs from quantity × unit price rounded half-up; lines that differ from the total by a cent come out `ok`; more than one model call; empty text reaches the model.
- Cases come from: the project's test fixture (Brightwell Paper), then invoices built from the charter and the code. No user examples or logs exist yet.
- Score: the share of cases passing, one run of each (`python evals/extract_invoice/score.py`).
