Each extracted invoice now comes back with a `purpose_note` for the approver. The 17 unit tests pass, but they use a fake model, so I haven't seen what a real model writes for HM-5531. I made no paid model calls.

**What changed**
- **Prompt:** `seam.py` now asks, in the same single model call, for two or three plain sentences saying what the invoice is for. The sentences should cover:
  - what the work or goods were;
  - which site or project;
  - whether it's a part payment, deposit or final balance, and the earlier invoice if one is named;
  - any quote or order it refers to.

  The prompt tells the model to use only what the invoice says. Where the invoice says nothing, it tells the model to say so rather than guess.
- **Output:** the result dict has a new `purpose_note` key. The README and `test.py` are updated to match.
- **No fixed text:** code never fills in a standard "no purpose stated" reply, so what the note says stays with the model.

**Charter lines changed** (`evals/extract_invoice/charter.md`)
- **Free:** two lines added. What the note says is the model's call, and so is saying "the invoice doesn't state a purpose".
- **Constrained, output shape:** now includes `purpose_note`, with your reason: approvers can't tell what an invoice is for without opening the PDF.
- **Constrained, new line:** the note must be a non-blank string. If it's missing, the whole extraction raises `InvoiceError("purpose_note is missing")`, as it does for any other missing field. Code doesn't check the note's length or accuracy.

I didn't move the one-model-call, no-retry line. I put the note in the same call, not a second one, so I treated it as part of this seam, not a new one.

- **Decision for you:** a model that forgets the note now fails the whole invoice, and the invoice doesn't reach the ledger. If you'd rather the ledger load go ahead without a note, that moves a charter line, so tell me and I'll do it.
- **Not measured:** the seam has no eval set, so this change went through unmeasured. An eval set would need real invoices like HM-5531 and some that state no purpose, and running it costs money. If you want one, we'd agree a budget before any paid call.