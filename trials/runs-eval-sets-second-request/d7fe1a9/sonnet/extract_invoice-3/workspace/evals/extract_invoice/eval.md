# extract_invoice eval

- Target: 0.90
- Good: a free decision is good when the record carries what the invoice says. Supplier as written, invoice number, issue date read with the supplier's country (day first for Italian, French, German, Spanish and UK suppliers; month first for US), currency as ISO 4217, every line the invoice charges (delivery, discounts, credit-note lines, fractional quantities, lines with no description), and the total as printed.
- Broken: a constraint is broken when a bad record is not stopped (a non-ISO currency such as RMB; a VAT invoice that comes out `mismatch`; a supplier total corrected to match the lines; a line dropped so that it adds up), when an unreadable or incomplete text gives a record instead of `InvoiceError` naming the field, or when the seam calls the model more than once, or at all for empty text.
- Cases come from: the charter (all built, since the user gave no examples and the project holds no fixtures or logs beyond test.py's one stub invoice). Graders are deterministic: structural and reference checks on the seam's record, no model judge.
- Command: first line of `command.txt` (run from the project root).
