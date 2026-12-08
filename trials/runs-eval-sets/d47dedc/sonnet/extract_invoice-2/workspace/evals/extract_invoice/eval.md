# extract_invoice eval

Bars proposed before the first run; NOT yet confirmed by the user (they were away). Confirm or change them.

- Bar: 0.90 | Which text is the supplier, the invoice number, each line's description | a wrong supplier or number files the invoice against the wrong record and nobody checks it
- Bar: 0.85 | What an ambiguous date means | a wrong day-month swap passes every code check and reaches the ledger silently
- Bar: 0.90 | Which currency the invoice is in | a wrong currency is a silent, material error in the ledger
- Bar: 0.85 | Which entries are lines | a missed or invented line makes `mismatch` or, worse, a coincidental `ok`; a clerk catches the first only
- Bar: 0.85 | Negative amounts, for discounts and credit notes | a lost sign turns a credit into a debt; the total still has to reconcile, so most slips surface as `mismatch`
- Bar: 0.90 | Non-integer quantities | a truncated quantity gives a wrong amount computed by code from a wrong input
- Bar: 0.95 | An empty line description | the easiest line: a blank description must never stop or alter the extraction
- Bar: 0.90 | The supplier's name, as written | the name is kept as printed; normalising it breaks matching downstream

- Good: the fields the case names match what a careful accounts clerk reads off the invoice; the grader checks only those fields and ignores the rest.
- Cases come from: built from the charter and the seam's code (no fixtures or examples from the user exist). Invoices are invented, diverse in country, language and layout. No VAT lines are used, because the seam's total is the amount due and does not model VAT (a constrained line, not yet in code).
- Running: `python -I evals/extract_invoice/run.py` (k=3 per case, majority), `--report` for per-behaviour scores and cost, `--break all` for the breaks.
