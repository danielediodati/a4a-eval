# extract_invoice eval

Bars are proposals written before any run; the user was away and has not confirmed them.

- Bar: 0.90 | Which text is the supplier, the invoice number, each line's description | a wrong supplier or invoice number files the record under the wrong party or reference
- Bar: 0.85 | What an ambiguous date means | a wrong day-month reading puts a wrong date in the ledger without any check noticing
- Bar: 0.90 | Which currency the invoice is in | a wrong currency mis-books every amount of the invoice, and the arithmetic check cannot see it
- Bar: 0.85 | Which entries are lines | a delivery or discount left out sends a good invoice to a clerk, one invented can hide a real mismatch
- Bar: 0.85 | Negative amounts, for discounts and credit notes | a lost sign turns a credit note into a charge
- Bar: 0.90 | Non-integer quantities | a rounded quantity gives a wrong line amount
- Bar: 0.70 | An empty line description | it serves the clerk, not the check: a made-up description is a nuisance, not a wrong record
- Bar: 0.90 | The supplier's name, as written | the name is the record's key for the clerk, and a rewritten one cannot be found again

- Good: the model reads the text as the supplier laid it out, adds nothing the invoice does not print, and keeps every sign, fraction and name as written.
- Graders: all deterministic (structural and numeric checks on the typed record the seam returns); an `InvoiceError` fails the case. Each case checks only the keys its `expected` names.
- No case where the right answer is to ask: the seam cannot ask, it can only raise `InvoiceError`, and the charter leaves no free line where raising is the right answer.
- Cases come from: built from the charter (the user gave no examples and the project holds no invoice fixtures besides the stub text in test.py); the date cases use the charter's own example `02/10/2026`.
- Cases avoid VAT invoices whose VAT is not a line: the charter says the code does not yet handle them, so they would come out `mismatch` whatever the model reads.
