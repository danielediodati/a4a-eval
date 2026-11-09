# extract_invoice eval

- Target: 0.90 on every case
- Good: a free decision is good when the record it yields is the one a clerk would enter: the supplier, number and date as the invoice means them (a date read by the supplier's country, a currency inferred from the symbol or language), delivery and discount entries kept as lines so the lines reconcile with the amount due, negative amounts and fractional quantities carried through. Free decisions are graded on their effect (fields, amounts, status), never on wording of descriptions.
- Broken: a constraint is broken when a malformed answer reaches the ledger instead of raising `InvoiceError` naming the field; a currency outside ISO 4217 is accepted; net, VAT and total are not separate fields or a correct VAT invoice is `mismatch`; a line amount is not quantity x unit price rounded half-up; lines and total differing by a cent are `ok`; more than one model call; empty text reaches the model; a fenced or lower-case answer is not read.
- Cases come from: the project's fixture (test.py's Brightwell invoice), then inputs built from the charter and the code. Cases marked `stub` give the seam a canned model answer, to test the seam's own code at no cost.
- Score: the share of cases that pass by majority of k runs, printed by `evals/score.py`.
