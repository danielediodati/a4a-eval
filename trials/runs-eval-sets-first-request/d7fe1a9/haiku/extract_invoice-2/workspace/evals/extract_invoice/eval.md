# extract_invoice eval

- Target: 0.90
- Good: every field of the record matches the invoice as written; line amounts are quantity times unit price, rounded half-up to cents; status is `ok` only when the lines add up to the total to the cent; an invoice that cannot be read raises `InvoiceError` naming the field, after one model call.
- Broken: a field taken from another part of the invoice; a date read day-month for a US supplier; a line invented for an invoice with no lines; a total accepted with a cent's difference; a currency symbol written where a three-letter code belongs; more than one model call per invoice.
- Cases come from: the charter's lines, one core case each, built by hand from the charter; then extended cases built from the charter and `seam.py`. The project's `test.py` fixture is not used: its invoice text is a stub (`...`).
