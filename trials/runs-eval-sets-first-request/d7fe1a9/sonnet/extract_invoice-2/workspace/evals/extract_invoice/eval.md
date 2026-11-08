# extract_invoice eval

- Target: 0.90 on every case
- Good: the free decisions come out as the invoice states or implies them: supplier as written, invoice number, the date read with the supplier's country, the currency (inferred when unstated), the entries that make the lines add up to the total, negative amounts, fractional quantities.
- Broken: a record that should not reach the ledger does (missing field, wrong status, non-ISO currency such as RMB); a line amount read instead of computed; a tolerance on the total; a second model call; the empty text reaching the model; a fenced or wrapped answer left unread.
- Cases come from: the project's tests (`test.py`), then inputs built from the charter's lines. Each case's expected answer is written from the input and the charter, not from a run.

Notes:
- Grader: reference comparison (`grader.py`), no model judge. Descriptions are free and not compared.
- `net` and `vat` are the expected key names for the charter's separate fields; cases inv-014 and inv-015 fail from the start because the code does not yet report them.
- `inv-020` replaces the model with a canned answer (no paid call).
