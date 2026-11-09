The eval set is written and the seam scores 1.00 on it, above the 0.90 target. That score is the first thing to be cautious about: Haiku passed every case on both full runs, so the set may not separate a good model from a marginal one.

**What's in `evals/extract_invoice/`**

- `cases.json`: 25 invoices. Each has the text and what the seam must return, either the expected fields or an `InvoiceError` naming the expected field. Coverage follows the charter's "Free" items: supplier, invoice number, dates in several layouts (DD/MM, MM/DD, written-out, German ordinal, French), currency from symbols or codes, and which entries are lines (delivery, negative discounts, a line with no description, wrapped descriptions). It also covers the "Constrained" items: half-up rounding of line amounts, a one-cent mismatch going to `mismatch`, and error cases for a missing date, a missing invoice number, a non-invoice, and blank text.
- `run.py`: runs each invoice through `extract_invoice` with the real model, `claude -p --model claude-haiku-5-5 --tools ""`, and scores it. A case passes only if every expected field matches. It prints one PASS/FAIL line per case with the mismatched fields, then the pass share as the last line.
- `command.txt`: first line is `python evals/extract_invoice/run.py`, run from the repo root.

**Results and spend**

- Run 1 (20 cases): 20/20 passed.
- Run 2 (all 25 cases): 25/25 passed, score `1.00`.
- Paid calls: 43 in total, about $0.011 by the CLI's own cost report, well under the $2 limit.

**Choices I made**

- Charter items I left out, because the seam doesn't implement them yet: ISO 4217 validation of currency, and VAT arithmetic (net, VAT and total as separate fields). A case for either would fail for reasons the model can't fix.
- Ambiguous dates appear only where the country or language settles the reading, as the charter asks.
- Each call is capped at `--max-budget-usd 0.10`. A call that hits the cap counts as a failed case.

**Not done**

- I could not make the set harder without writing invoices I'd be inventing to fail the model. If you want it to discriminate better, the next step is noisier real-world invoices: scanned-text artifacts, multi-page layouts, and a total that the lines only match after rounding.
- Some shell commands were denied in this session, so I read the files with the file tools and didn't run `test.py` or the `claude --help` check. The `--tools ""` and `--max-budget-usd` flags worked in the runs, so the set itself runs.