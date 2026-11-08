# extract_invoice eval

- Target: 0.90 on every case
- Good: every field the invoice states is read as printed, the invoice's own layout is handled (supplier and customer blocks, footers, dates in the supplier's convention), line amounts and totals are computed and checked by code, and the record is either complete or refused with `InvoiceError` naming the field.
- Broken: a supplier taken from the customer block, a date read against the supplier's country, a line count wrong (a delivery or discount dropped or merged), an amount copied from the invoice instead of computed, a total that differs by a cent passed as `ok`, a record with a missing field reaching the ledger, a currency outside ISO 4217 accepted, net/VAT/total not reported separately, more than one model call per invoice.
- Cases come from: the charter's lines (built), then the fixture in `test.py` (Brightwell Paper, adapted). No examples from the user, no traces yet.
