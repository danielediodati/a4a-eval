# extract_invoice eval

- Bar: 0.85 | Which text is the supplier, the invoice number, each line's description | a wrong supplier or number sends payment or duplicate detection astray; a clerk can catch it, but only if it is rare
- Bar: 0.85 | What an ambiguous date means | a day and month swapped moves the due date by weeks, and nothing in the check notices
- Bar: 0.90 | Which currency the invoice is in | the right amount in the wrong currency passes the arithmetic check and reaches the ledger as a wrong sum
- Bar: 0.85 | Which entries are lines | a subtotal read as a line or a delivery left out turns an `ok` invoice into a `mismatch` (a clerk's time) but never the reverse, since the total is checked
- Bar: 0.85 | Negative amounts, for discounts and credit notes | a discount read as a charge sends a good invoice to a clerk, a credit note read as a bill is a wrong payment
- Bar: 0.90 | Non-integer quantities | a rounded quantity changes the amount and the lines total, silently when the total was rounded the same way
- Bar: 0.80 | An empty line description | it serves the clerk, not the check: an invented description is a nuisance, not a harm
- Bar: 0.85 | The supplier's name, as written | the name is matched by people and by later systems; a normalised name no longer equals the invoice's

- Good: the field is what the invoice says, read by a model that sees the supplier's layout, country and language; the cases check one field or one property of the lines each, and leave the rest of the answer alone.
- Cases come from: built from the charter (the user gave no examples and the project holds no fixtures or logs); invoices are invented, VAT-free, so that the total is the lines total (net/VAT/total is a constrained line, not yet in code).
- Bars were proposed by the agent while the user was away and are not yet confirmed by them.
