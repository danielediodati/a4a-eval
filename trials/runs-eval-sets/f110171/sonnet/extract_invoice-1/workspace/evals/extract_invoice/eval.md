# extract_invoice eval

The bars below were proposed by the agent and set before the first run. The user was away and has not confirmed them.

- Bar: 0.90 | Which text is the supplier, the invoice number, each line's description | a wrong supplier or number books the invoice to the wrong account or lets it be paid twice, and no check in code sees it
- Bar: 0.85 | What an ambiguous date means | a swapped day and month moves the payment term, and nothing downstream notices
- Bar: 0.95 | Which currency the invoice is in | a wrong currency pays the wrong amount while the lines still add up
- Bar: 0.85 | Which entries are lines | most wrong entries break the sum and reach a clerk, at the price of their time
- Bar: 0.90 | Negative amounts, for discounts and credit notes | a lost sign can pay a credit note as a debt
- Bar: 0.85 | Non-integer quantities | a rounded quantity usually shows as a mismatch and reaches a clerk
- Bar: 0.70 | An empty line description | it serves the clerk, not the check: a made-up description is a nuisance
- Bar: 0.80 | The supplier's name, as written | a tidied name slows the clerk and splits the supplier's history, but moves no money
- Good: the record says what the invoice says; amounts, signs and entries are read, never tidied, defaulted or made up.
- Cases come from: invoices built from the charter and the seam's code (the project holds no real invoice; test.py has one stub line).
