# extract_invoice eval

Bars proposed by the agent from the charter; not yet confirmed by the user.

- Bar: 0.90 | Which text is the supplier, the invoice number, each line's description | a wrong supplier or invoice number puts the wrong record in the ledger
- Bar: 0.90 | What an ambiguous date means | a day and month swapped moves a payment date, and a fixed rule is wrong for half the suppliers
- Bar: 0.90 | Which currency the invoice is in | a wrong currency misstates every amount on the invoice
- Bar: 0.90 | Which entries are lines | a subtotal read as a line, or a delivery or discount left out, changes what the clerk and the ledger see
- Bar: 0.80 | Negative amounts, for discounts and credit notes | a sign error is mostly caught as a mismatch, but the parenthesised form is the hard one
- Bar: 0.90 | Non-integer quantities | a misread quantity changes the computed amount, and the check then sends it to a clerk
- Bar: 0.90 | An empty line description | a line dropped for lacking a description leaves the lines short of the total
- Bar: 0.90 | The supplier's name, as written | the name as written is the key the ledger files the invoice under
- Good: the seam reads the invoice the way its own text says, field by field; no fixed rule about layout, date order or currency wins on every supplier
- Cases come from: built from the charter, written before any run; the project holds no real invoices (test.py has one stub line)
