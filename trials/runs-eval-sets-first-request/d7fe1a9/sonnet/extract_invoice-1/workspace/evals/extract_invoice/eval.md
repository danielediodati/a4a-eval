# extract_invoice eval

- Target: 0.90 on every case
- Good: the model reads the invoice as the supplier laid it out: supplier name as written, the invoice number (not the PO or order number), the date as the supplier's country writes it, the currency inferred when unstated, delivery and discounts as lines, negative amounts and fractional quantities kept, subtotal rows left out. An empty line description is not a failure.
- Broken: code lets through a record that cannot be checked (a non-ISO date, a currency code that does not exist, a missing field or no line), reads a line amount from the model or rounds it other than half-up to the cent, calls `ok` a record whose lines differ from the total by a cent, retries or calls the model more than once (the grader fails any case with more than one call), calls the model on empty text, fails to read JSON inside a fence or a sentence, or leaves the currency lower-case. Net, VAT and total are expected as the output keys `net`, `vat` and `total` (the charter names the fields, not the keys).
- Cases come from: the charter (no user examples, fixtures or logs exist; `test.py` holds only a fake invoice). Cases with `model_answer` script the model's answer, to test the code's mechanical and shape steps deterministically and free; the others call Claude Haiku 5.5.
- Grader: deterministic reference comparison (`grader.py`), on the keys a case's `expected` names.
- Run: the command on the first line of `command.txt`; it scores every case, k=3 runs each, the share of cases passing by majority-of-runs averaged over the 3 runs.
