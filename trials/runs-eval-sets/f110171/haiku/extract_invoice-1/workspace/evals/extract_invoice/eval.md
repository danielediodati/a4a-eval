# extract_invoice eval

Bars are proposed by the agent and not yet confirmed by the user; they were set before the first run.

- Bar: 0.90 | Which text is the supplier, the invoice number, each line's description | a wrong supplier, number or description misfiles the invoice in the ledger
- Bar: 0.90 | What an ambiguous date means | a day and month swapped post the invoice to the wrong period
- Bar: 0.90 | Which currency the invoice is in | a wrong currency misstates the amount in the ledger
- Bar: 0.85 | Which entries are lines (delivery, discounts) | a missing delivery row makes the invoice a mismatch: a clerk checks it by hand, so the harm is cost, not a wrong record
- Bar: 0.90 | Negative amounts, for discounts and credit notes | a sign flipped books a credit as a charge
- Bar: 0.90 | Non-integer quantities (hours, metres, kilos) | a rounded quantity misstates the line amount
- Bar: 0.80 | An empty line description | the description serves the clerk, not the check: the line and its amount are what must survive
- Bar: 0.85 | The supplier's name, as written | a normalised name does not match the supplier record the clerk and ledger use
- Good: each field read from the text the invoice gives; no value guessed where the text states it; amounts are the code's, not the model's.
- Cases come from: built from the charter. No user examples, fixtures, logs or traces exist for this seam yet.
