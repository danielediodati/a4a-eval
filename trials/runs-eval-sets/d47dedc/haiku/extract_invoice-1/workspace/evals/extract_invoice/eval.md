# extract_invoice eval

Status: the bars below are PROPOSED by the agent and not yet confirmed by the user. They were set before any run of this set. The user confirms or changes them.

- Bar: 0.90 | Which text is the supplier, the invoice number, each line's description | the record reaches the ledger under the wrong supplier or number when this is wrong
- Bar: 0.90 | What an ambiguous date means | a day and month swapped put the invoice in the wrong period, and no code check sees it
- Bar: 0.90 | Which currency the invoice is in | a wrong currency misstates the amount in the ledger, and no code check sees it
- Bar: 0.85 | Which entries are lines | a missing charge becomes a mismatch that goes to a clerk, so the cost is a clerk's time
- Bar: 0.90 | Negative amounts, for discounts and credit notes | a sign dropped on a credit note doubles the amount in the ledger
- Bar: 0.90 | Non-integer quantities | a rounded quantity gives a wrong line amount
- Bar: 0.80 | An empty line description | a blank description costs the clerk a look, not the record
- Bar: 0.85 | The supplier's name, as written | a supplier written differently from the invoice is harder to match by hand

- Good: each field of the record matches what the invoice says; the lines and status follow from the invoice's own rows, not from a guess.
- Cases come from: built from the charter. The project holds no fixtures, logs or traces of real invoices yet.
- Direction: a case names only the fields its behaviour checks; the grader leaves the rest alone. Constrained lines (answer shape, ISO 4217 codes, VAT and net fields, arithmetic in code, one call) are not measured here; the project's own tests cover them.
