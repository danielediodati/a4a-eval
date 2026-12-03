Each extracted invoice now comes with a `note` for the approver: two or three sentences in plain English saying what the invoice is for, taken only from what the invoice says. The unit tests pass, but the note hasn't been tried with a real model yet, so I don't yet know how good the notes are.

**How it works** (`seam.py`)
- **Same model call:** the request that already reads the supplier, number, date and total now also writes the note, so there is still exactly one call per invoice. A separate call would have broken the one-call rule in the extractor's charter (`evals/extract_invoice/charter.md`, the file that sets what the model decides and what code enforces). Your request didn't need that.
- **What the model is told:**
  - The approver already sees the figures.
  - Look anywhere on the page for what the invoice is for: a "Re:" line, the line descriptions, payment terms, footnotes.
  - Report what the goods or work were, which site or project, whether it's a deposit, part payment or final balance (and which earlier invoice it follows), and any quote or order it refers to.
  - Add nothing the invoice doesn't say. If it doesn't say what it's for, the note says so.
  - I left your HM-5531 example out of the instructions, so the model works it out from each invoice rather than copying a model answer.
- **Missing note:** if the model leaves the note out, you get `InvoiceError("note is missing")`, the same as any other missing field, and a person handles that invoice. One downside: that invoice won't load into the ledger until someone deals with it. I chose this over a stock fallback like "the invoice doesn't say what it's for", because that sentence would be a claim nobody had checked. If you'd rather a missing note never held up the ledger, I can leave it empty instead.
- **What code doesn't check:** the note is only trimmed of spaces. Code doesn't count sentences or judge content, and the note has no effect on `status` or any other field.

**Charter:** this is a change to the existing extractor, not a new model decision point, and I've updated its charter in the same change:
- **New "Free" line:** writing the note, including judging when the invoice says nothing about its purpose. The reason is the one you gave: approvers couldn't place invoices from the figures alone, HM-5531 sat for nine days and lost its discount, and every supplier writes this differently.
- **New "Constrained" line:** the note comes from the one call, it is required, and code never fills in a stock note.
- **No existing lines moved.**

**Tests and docs:** four new unit tests cover the note being trimmed, being asked for in the single call, a missing note raising the error, and the note not affecting `status`. All 18 tests pass. The README describes the new field.

**Not done:** there are no test invoices for this yet, so nothing has checked the notes on real invoices. The main thing to check is that notes don't make things up, especially on invoices that say nothing about what they're for. A useful next step is a small set of real invoices like HM-5531, including some that give no purpose, run through a model and checked against what each note should say. That costs money, so I'd agree a budget with you first. Do you want me to set it up?