# extract_invoice eval

- Target: 0.90 on every case
- Good: every field reads as the invoice states it: supplier and invoice number as written, dates in the supplier's own convention, the currency of the invoice, each line with its quantity, price and amount, and a status that matches the arithmetic.
- Broken: a field read wrong or missing; a date day and month swapped; a line dropped, invented or taken from a subtotal or VAT row; a total that does not match the lines reported as `ok`; an answer that is not the one shape, or more than one model call for an invoice.
- Cases come from: a fixture the project holds (`test.py`, the Brightwell invoice), then inputs built from the charter. No examples from the user yet.
