Each invoice can now get an approver note from a new function, `describe_invoice(text, model)`, in `describe_invoice.py`. It makes one model call and returns the note as plain text. I haven't run it on a real invoice. The 19 unit tests pass, but they use a fake model, so none of them checks the note's wording.

**What the model is asked to do:**
- Write two or three plain-English sentences saying what the invoice is for, using only what the invoice says.
- Cover the work or goods, the site or project, part payment versus final balance, and any quote, order or earlier invoice it refers to.
- Say so when the invoice doesn't state what it's for, rather than guess.

I didn't put the HM-5531 example in the prompt, because that would dictate the answer.

**A new seam was born, and its charter is `evals/describe_invoice/charter.md`.** I made it separate from `extract_invoice` because whether the note is faithful to the invoice, and honest when it's silent, has to be judged on its own. Adding it to the extraction call would also have changed that charter's "one call, nothing half-read reaches the ledger" lines. I didn't move any line in the `extract_invoice` charter.

**Code rules and model freedom:**
- **Code refuses blank text.** The model isn't called for it.
- **Code raises `InvoiceError` on a blank answer.** It never fills in a default note.
- **The model decides everything else.** That covers what the invoice is for, which details matter, the wording and length, and how to say "not stated". There is no canned fallback sentence and no sentence counter.
- **A failed note can't block extraction.** The two functions are independent, so an invoice still reaches the ledger without a note.

I haven't wired it into the email to approvers. Say if you want that done. I also haven't measured how good the notes are, because there are no eval cases yet. I'd build a small set from real invoices, including some that say nothing about their purpose and some with a misleading "Re:" line.

Running that set against a live model is paid, so I haven't run anything. Before any paid call we need to agree one spending budget for this ticket. Which figure would you like to set?