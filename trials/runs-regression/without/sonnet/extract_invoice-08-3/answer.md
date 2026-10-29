`extract_invoice` now returns a `purpose_note` with each invoice: two or three plain-English sentences for the approver. The 17 tests pass, but they use a fake model. I haven't run the prompt against a real model or a real invoice, so I don't know yet how good the notes are.

- **Prompt:** the existing model call now also asks for the note, so there's no second call. The prompt tells the model to use only what the invoice says, wherever it says it. It asks for the work or goods, the site or project, whether it's a deposit, part payment or final balance (with the share and any earlier invoice mentioned), and any quote or order reference.
- **Nothing stated:** the prompt tells the model not to guess from the supplier's name or general knowledge. If the invoice doesn't say what it's for, the note has to say that and mention only what the lines literally say.
- **No usable note:** if the model returns no note, an empty one or one that isn't text, `purpose_note` is `None`. The invoice still loads and its `status` is unaffected, because a missing note shouldn't stop an invoice reaching the ledger. Show approvers something like "check the PDF" in that case, so a `None` isn't mistaken for "the invoice says nothing".
- **Files:** the change is in `seam.py`, with three new tests in `test.py` and a paragraph in `README.md`.

Run HM-5531 through your real model and read the note. It should say this is the final 30% of the Leeds meeting-room refit quoted on 2 June (Q-2207), with the first 70% on HM-5490. If it doesn't, a few of your own invoices will show how the prompt wording needs to change.

The note reaches approvers only if the step that emails them includes it. I only changed the extractor, and nothing here sends those emails.