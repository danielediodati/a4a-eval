I changed the prompt so the model is told about day/month order, but I haven't measured it. Doubtful dates are rejected rather than flagged, and a real flag needs a charter line to move. The 16 unit tests pass.

**What changed**
- **Prompt (`seam.py`):** It now says a numbers-only date may have day and month in either order. The model should settle it from what the invoice shows: the supplier's country, address, currency and language, other dates, a day above 12, or a month name. If the invoice doesn't settle it, the model returns `issue_date: null` instead of guessing.
- **What happens to a null date:** The existing required-field check turns it into `InvoiceError("issue_date is missing")`. The invoice goes to a clerk and never reaches the ledger. The charter lists reading and normalising the date as free for the model, so this only gives the model criteria.
- **Tests (`test.py`):** Two new tests cover the null-date error and the prompt wording.

**What this doesn't do**
- **Not measured:** There is no eval set for this seam, so I can't say whether the model now reads Brightwell's `05/08/2026` as 5 August. I also can't say how often it refuses a date it could have settled. Running real invoices through the model is paid, and I haven't started it.
- **Refuse or flag:** An unsettled date is an error. It can't be loaded "with a warning". Loading it with a warning needs a new output field or a third `status` value. The charter fixes the output keys and limits `status` to `ok` or `mismatch`, so that is a line I'd be moving. I haven't moved it, because you haven't asked me to.

**Questions for you**
1. Do you want unsettled dates to be refused, which is what happens now? Or do you want them returned for a clerk to review, with a flag? The second moves the charter lines on output shape and `status`.
2. May I build a small eval set? It would have Brightwell, the US `03/04/2026` case, and invoices that really are ambiguous, plus ones with a month name or a day above 12. I'd run it before and after the prompt change. Please propose or approve a spending budget for the whole ticket. I'd suggest starting with the cheapest model and a few dozen calls, but you set the cap.