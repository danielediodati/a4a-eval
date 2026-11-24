Each extracted invoice now comes with a `purpose_note`: two or three plain sentences saying what the invoice is for, taken only from the invoice text. The 17 unit tests pass, but I haven't run the real model on any invoice, so I don't know yet what it writes for HM-5531.

**What changed**
- **`seam.py`:** the existing prompt now also asks for `purpose_note`. It asks for the work or goods, the site or project, whether it's a part payment, deposit or final balance, and any quote, order or earlier invoice referred to. It says to use only what the invoice states, and to say so if the invoice doesn't say what it is for. The prompt has no fixed wording for the silent case.
- **Same call:** the note comes back in the same single model call as the other fields, so there is no extra cost per invoice.
- **Code check:** the code only checks that the note is present and non-blank, and trims it. It doesn't count sentences or judge the content. A missing or blank note raises `InvoiceError("purpose_note is missing")`. The note has no effect on `status`.
- **Tests, README and charter:** I added tests and updated the README and `evals/extract_invoice/charter.md`.

**Charter lines**
- You named this move, so I added the note as a free decision for the model and a presence check in code. I also added the note to the output description. The reason I recorded is that approvers couldn't tell what an invoice was for from the figures.
- I moved no existing line. The one-call budget and the `status` rule are as before. I did not create a new seam, because the note is part of this one.

**Decision for you:** I made the note required, in line with the charter's rule that a missing value is never defaulted. The catch is that if the model leaves the note out, the whole extraction fails, not only the note. If you'd rather the invoice still reach the ledger with the note empty, that changes a charter line, so tell me and I'll make that move.

**Not done: measuring the note.** There's no eval set for this seam, so nothing measures whether the notes are good. The checks would be that HM-5531 yields "final 30% of the Leeds refit, quote Q-2207, 70% on HM-5490", and that silent invoices say so and don't invent a purpose. Running that needs a paid model run. Before any paid call I'd agree a spending budget for the ticket with you. I can draft the eval cases first, which cost nothing, if you want.