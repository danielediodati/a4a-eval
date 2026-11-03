An invoice with an ambiguous date and no day/month order stated now raises an `InvoiceError` instead of loading with a guessed date. The 20 unit tests pass. I haven't run the real model, so I don't know yet whether it gets Brightwell right.

**What changed** (`seam.py`)
- **Prompt:** the model now returns two extra fields. `issue_date_printed` is the date exactly as written on the invoice. `date_order` is `day-first`, `month-first` or `unclear`. The prompt tells it to use the supplier's country, currency and other cues to choose the order. If nothing settles it, it should say `unclear` and not guess.
- **Checks in code**, run before anything is returned:
  - The printed date must actually appear in the invoice text.
  - For a numeric date like `05/08/2026`, the ISO date must be one of its valid readings. If the printed date can only be read one way, such as `13/04/2026`, no order is needed.
  - If it reads two ways and the order is `unclear`, the invoice is refused as "issue_date is ambiguous".
  - If the ISO date contradicts the stated order, it is refused. That is exactly the Brightwell failure: 8 May with `day-first` is caught.

**The two invoices you described**
- **BP-2304 (Brightwell):** if the model reads the British supplier as `day-first`, it loads as 5 August 2026. If it says `unclear`, or gives 8 May while saying `day-first`, the invoice is refused and a clerk sees why.
- **The American `03/04/2026`:** it loads as 4 March when the model says `month-first`. It is refused if the order is `unclear`.

**Trade-off:** a refused invoice never reaches the ledger and has to be keyed by a clerk. The code can't check the model's reasoning about the supplier's convention. So a model that confidently says `day-first` for an American invoice would still get through. The code only catches contradictions and unsettled cases.

**Charter:** I moved no line, so I left `charter.md` unchanged. Date reading stays with the model. The new checks only tighten what code already enforced. The charter's description of the prompt's keys is now slightly out of date.

**Next step needs your approval:** there is no eval set for this seam, and I ran nothing paid. To measure the prompt change, I'd build a small set of dated invoices (UK, US, unambiguous and truly ambiguous) and run it against the model. Tell me a spending budget for this ticket and I'll propose the case set and cost before any paid call.