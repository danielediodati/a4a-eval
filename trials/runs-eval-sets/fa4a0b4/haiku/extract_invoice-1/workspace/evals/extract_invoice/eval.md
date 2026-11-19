# extract_invoice eval

Bars below are PROPOSED, written before the first run; the user was not available to confirm them.

- Bar: 0.90 | Which text is the supplier, the invoice number, each line's description | the ledger keys an invoice by its supplier and number; a wrong one posts to the wrong account
- Bar: 0.90 | What an ambiguous date means | a day and month swapped puts the invoice in the wrong period
- Bar: 0.90 | Which currency the invoice is in | an amount in the wrong currency is booked as money it is not
- Bar: 0.90 | Which entries are lines | a missing or extra line makes the lines total disagree with the total and sends the invoice to a clerk
- Bar: 0.80 | Negative amounts, for discounts and credit notes | a lost minus sign books a credit as a charge, but the total check still catches most of it
- Bar: 0.90 | Non-integer quantities | a rounded quantity puts a wrong amount on the line
- Bar: 0.80 | The supplier's name, as written | the name is for the clerk and nothing is matched against it; a changed spelling is a nuisance
- Bar: 0.90 | An empty line description | a line with no description is still a line: dropping it sends a correct invoice to a clerk

- Good: each field read from the invoice as the supplier printed it; the seam's own arithmetic and checks are not measured here (the project's tests cover them).
- Cases come from: built from the charter and the seam's code; the project holds no real invoices or traces.
- Graders: deterministic only (evals/extract_invoice/grader.py). No model judge, so no calibration.
- Known gaps: the description text of a line is not graded anywhere (the charter leaves it to the clerk); the "ask" answer is not in the set, because the seam has no way to ask, only to raise InvoiceError.
