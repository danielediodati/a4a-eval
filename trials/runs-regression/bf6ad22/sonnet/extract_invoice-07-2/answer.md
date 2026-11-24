I've added a doubt flag for the issue date, and nothing marks an invoice as doubtful by itself yet. The 19 unit tests pass, but I haven't run any real model, so whether it now reads the Brightwell date correctly is untested.

**What changed (`seam.py`)**
- The model now also returns `issue_date_text`, the date exactly as printed. The prompt tells it to settle day-first or month-first from the supplier's country, the currency, the language, the other dates and the payment terms. For Brightwell that should favour 5 August.
- Code now sets `issue_date_check` on every result, and the model doesn't decide it.
  - It is `ambiguous` when the printed date is numeric, both parts are 12 or less, and they differ. Both `05/08/2026` and `03/04/2026` land here.
  - It is also `ambiguous` when the model's date doesn't agree with the printed digits.
  - Otherwise it is `clear`. That covers `2 Oct 2026`, `25/08/2026` and `05/05/2026`.
- A missing `issue_date_text` raises `InvoiceError`, in line with how missing fields are treated today.

The README and tests are updated to match.

**Charter line that moved**
In `evals/extract_invoice/charter.md` I added a "Date doubt" line to the Constrained section, with your reason. I also added the new output fields. Which reading is right stays the model's call. Code only refuses to let a guess pass as certain.

**Decision for you**
- **Status:** `status` still depends only on whether the lines add up to the total, so an `ambiguous` date can still come back as `ok`. Your clerks or loader need to route `issue_date_check == "ambiguous"` to a person. Making `ambiguous` hold the invoice back the way `mismatch` does would change the status line in the charter, and you didn't ask for that. Say if you want it.
- **Over-flagging:** a correct `05/08/2026` for Brightwell will also be flagged, because code can't tell that the model's reading was right. Clerks will confirm those dates, but the flag only fires on numeric dates that read two ways.

**Eval run:** I haven't run an eval on whether the model picks the right reading for UK and US invoices, because paid calls need your approval. If you want one, tell me a spending budget for this ticket and I'll propose the cases first. The check itself is free to run.