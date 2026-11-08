# extract_invoice eval

- Target: 0.90 on every case
- Good: the free readings are right for the invoice in front of the model: supplier and number as written, the date read with the supplier's country, the currency inferred when not stated, discounts and delivery taken as lines, negative and fractional amounts kept.
- Broken: an answer the shape refuses is not an `InvoiceError`; an invalid ISO 4217 code reaches the ledger; net, VAT and total are not separate fields; a line amount is not quantity × unit price rounded half-up; lines that differ from the total by a cent are `ok`; more or fewer than one model call; empty text reaches the model.
- Cases come from: built from the charter (no examples or fixtures were given, the project holds none).
- Grader: deterministic, exact to the cent (`grader.py`); no model judge.
- Command: `python evals/extract_invoice/run.py` (3 runs per case, majority; score on the last line).
