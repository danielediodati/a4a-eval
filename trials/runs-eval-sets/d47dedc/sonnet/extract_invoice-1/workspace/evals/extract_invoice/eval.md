# extract_invoice eval

Bars below are PROPOSED by the agent; the user was away and has not confirmed them. They were written before the first run.

- Bar: 0.85 | Which text is the supplier, the invoice number, each line's description | a wrong supplier or number sends the invoice to the wrong record; the clerk catches some, not all
- Bar: 0.85 | What an ambiguous date means | a swapped day and month is a wrong record that looks right; the charter says the model sees the supplier's country
- Bar: 0.85 | Which currency the invoice is in | a wrong currency is a wrong amount in the ledger
- Bar: 0.85 | Which entries are lines | a delivery or discount read wrongly turns an ok invoice into a mismatch, or hides one
- Bar: 0.85 | Negative amounts, for discounts and credit notes | a lost sign books a credit as a debt
- Bar: 0.85 | Non-integer quantities | a rounded quantity gives a wrong line amount
- Bar: 0.80 | An empty line description | it serves the clerk, not the check: a wrong description costs less than a wrong amount
- Bar: 0.90 | The supplier's name, as written | there is no registry; the name must be what the invoice says, accents, case and legal form included

- Good: the record matches what the invoice says, read with the supplier's country and language in mind; the model invents nothing.
- Cases come from: built from the charter (the user gave no examples and the project holds no invoice fixtures besides test.py's one).
- The grader is deterministic and checks only what a case's `expected` names; amounts, status and totals are computed by the seam's code, so cases check what the model reads (quantities, prices through `lines_total`, signs).
