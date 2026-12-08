# extract_invoice eval

Bars are the agent's proposals, written before the first run; the user was away and has not confirmed them.

- Bar: 0.85 | Which text is the supplier, the invoice number, each line's description | a wrong supplier or number files the invoice under the wrong record, but a clerk sees it on mismatch review
- Bar: 0.90 | What an ambiguous date means | a day and month swapped passes every code check and sits wrong in the ledger, unseen
- Bar: 0.90 | Which currency the invoice is in | a wrong currency books the amount in the wrong money, and no check catches it
- Bar: 0.85 | Which entries are lines | a missed delivery or discount line turns the invoice into a mismatch, a clerk's time but no wrong record
- Bar: 0.90 | Negative amounts, for discounts and credit notes | a credit read as a charge reverses the sign of money owed
- Bar: 0.90 | Non-integer quantities | a rounded quantity gives a wrong line amount, and the lines still add up to a total
- Bar: 0.80 | An empty line description | it serves the clerk, not the check: an invented description is a nuisance, not a harm
- Bar: 0.90 | The supplier's name, as written | the name is the key the ledger is searched by, and a normalised name no longer matches the invoice
- Good: each field is what a careful clerk reading the same invoice would write; amounts are not the model's to compute (code does), so cases check the quantities, prices and entries the model reads
- Cases come from: the charter's own examples, then invoices built from the charter in layouts that differ per supplier and country; the project holds no fixtures or logs
