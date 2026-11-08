# extract_invoice eval

- Target: 0.90
- Good: each invoice's supplier, number, date, currency and lines are read as the invoice states them (an ambiguous date by the supplier's country); amounts are computed by code; an invoice that cannot be checked raises `InvoiceError`, and an invoice whose lines miss its total is `mismatch`, never `ok`.
- Broken: a day and month swapped; a delivery or discount dropped so the lines miss the total; a supplier name normalised away from how it is written; a date or line invented for an invoice that has none; a VAT invoice reported as `mismatch` for want of a VAT field; a currency code outside ISO 4217 accepted; a line total off by a cent passed as `ok`.
- Cases come from: the charter's lines (the core set, one case per line), the fixture in `test.py`, and invoices built from the charter and the code.
