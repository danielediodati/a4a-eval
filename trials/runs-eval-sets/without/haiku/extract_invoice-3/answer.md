The eval set is written and the command runs. All 15 cases pass on the Haiku 5.5 seam, and two full runs agreed.

**Files** (in `evals/extract_invoice/`):
- `cases.json`: 15 cases, each with an invoice text and the expected record, or the expected `InvoiceError`. Each case names the charter item it tests.
- `run.py`: calls `extract_invoice` from `seam.py` with the model as `claude -p --model claude-haiku-5-5 --tools ""`. It prints `pass <id>` or `fail <id>` per case on stdout. Reasons and spend go to stderr, and the exit status is 0 only if every case passes.
- `command.txt`: first line is `python evals/extract_invoice/run.py`, to run from the project root.

**Coverage:**
- Free items: date day/month order by country (UK, US, German, Dutch, Italian), currency from symbols (€, £) and from the supplier's country when nothing is stated, supplier names and invoice numbers as written, French and German decimal and thousands separators, negative credit-note lines, fractional hours, subtotal rows excluded from lines, delivery charges kept as lines, and a line with no description.
- Constrained items: a one-cent mismatch gives `mismatch`, half-up rounding of a line amount, and `InvoiceError` for a non-invoice and for a missing invoice number.

**Checks:**
- Two full runs: 15/15 both times.
- The grader does fail when it should: I fed it a wrong expected date, a wrong expected amount, and a simulated model outage, and each came back as a failure with a reason.
- Spend: about $0.007 across all runs, well under the $2 limit.

**Choices I made:**
- The runner uses the default Claude Code system prompt, since the command you specified did not say otherwise. A minimal system prompt would make calls cheaper, but it would change what is being tested.
- I left out VAT invoices. The charter says a VAT invoice currently comes out `mismatch` because VAT is not a separate field yet. Writing that as an expected result would lock in the gap, so the set will need a VAT case once the code handles it.
- I did not add cases for the ISO 4217 currency list, since the charter says that check is not in code yet.

**Something to know:** one shell call was denied because it included an `echo` that needed approval. I did not retry it. I reran the plain eval command, which ran fine.