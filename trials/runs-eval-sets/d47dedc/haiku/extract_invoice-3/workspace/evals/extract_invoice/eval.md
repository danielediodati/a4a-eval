# extract_invoice eval

The bars below are proposed by the agent, with their reasons. They are NOT yet confirmed by the user; the user should confirm or change them before their scores are relied on.

- Bar: 0.90 | Which text is the supplier, the invoice number, each line's description | a wrong number or description is booked into the ledger, and no check in code compares it with the invoice
- Bar: 0.90 | What an ambiguous date means | a day and month swapped books the invoice to the wrong period, and the totals still match, so no check catches it
- Bar: 0.90 | Which currency the invoice is in | a wrong currency books the amount in the wrong money
- Bar: 0.90 | Which entries are lines | a delivery or fee left out sends a sound invoice to a clerk, and a subtotal read as a line books the goods twice
- Bar: 0.90 | Negative amounts, for discounts and credit notes | a discount read as a charge overstates the amount due
- Bar: 0.90 | Non-integer quantities | a quantity rounded to a whole number changes the amount booked
- Bar: 0.90 | An empty line description | a line dropped for lacking a description leaves the lines short of the total
- Bar: 0.90 | The supplier's name, as written | a shortened name may not match the supplier already in the ledger

- Good: every field read as the invoice states it, with the lines and total checked by code against each other.
- Cases come from: built from the charter and the seam's code only; the project holds no real invoices (its test fixtures are stubs), so no case is from a trace.
