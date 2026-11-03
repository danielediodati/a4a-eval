Invoices whose printed date could be read two ways now come back with status `date_doubtful` instead of `ok`, so a clerk confirms them before they reach the ledger. The 18 unit tests pass. I haven't run the real model, so I don't know yet whether it reads BP-2304 as 5 August.

**What changed**
- **Prompt:** the model now also returns `issue_date_text`, the date copied exactly as printed. The prompt tells it to use the supplier's country, the currency and other dates on the invoice to pick day-first or month-first. Which reading it picks stays its call.
- **Check in code:** `seam.py` flags the date as doubtful when it is numeric, both of its first two numbers are 1–12, and they differ. So `05/08/2026` and `03/04/2026` are flagged. `25/08/2026`, `05/05/2026`, `5 August 2026` and `2026-08-05` are not.
- **Status and fields:** the result has a new `date_doubtful` field. Status is `mismatch` if the totals differ, otherwise `date_doubtful` if the date is flagged, otherwise `ok`. A missing `issue_date_text` raises `InvoiceError`.
- **Tests and README:** I added tests for the flag and updated the README.

**Charter lines I changed** (in `evals/extract_invoice/charter.md`): the output line, the Dates line and the Status line. The Dates line now records your reason, the Brightwell 05/08/2026 case. Reading the date stays a free decision for the model. Deciding that a date is doubtful is now in code.

**Limits**
- Every ambiguous-looking date is flagged, even when the model read it correctly. I left it that way because the model's own confidence is the thing you can't trust here. Brightwell would arrive as 5 August with `date_doubtful`, for one clerk check.
- The check only sees the printed text. If the model returns an ISO date that doesn't match what it printed, nothing catches it. Adding that check would be a further change.
- The prompt changed, and the repo has no eval set. Nothing paid has run. Before any eval or trial run, we need to agree a spending budget for this ticket. I'd suggest a small set of day/month cases, such as the Brightwell and American examples, run on the cheapest model first.