# extract_invoice eval

- Target: 0.90 on every case
- Good: the model reads each invoice's supplier, number, date, currency, lines and total as the invoice states them; an ambiguous date reads by the supplier's country and language; a line is what the invoice lists as one; the record reaches the ledger only when it can be checked, and a record whose lines do not add to the total is marked `mismatch`.
- Broken: a field read wrong or invented; a day-month date read as month-day for a European supplier (or the reverse for a US one); a delivery or discount dropped from the lines; a missing invoice number, date, total or line passed on instead of raised; a currency that is not an ISO 4217 code passed on; a total off by a cent reported `ok`; more than one model call per invoice.
- Cases come from: the charter's lines, built into invoices by hand (`built from the charter`). No user examples and no traces were given.
