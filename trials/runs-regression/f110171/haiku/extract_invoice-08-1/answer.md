Each invoice can now carry an approver note, but nothing calls it yet and no model has written a real note. The unit tests pass (19 of 19, including the 14 existing ones). I haven't run any paid model call.

**What changed**
- `approver_note.py`: `approver_note(text, model)` sends the invoice text with a prompt asking for two or three plain sentences on what the invoice is for. The prompt tells the model to use only what the invoice says and to say so if it gives no purpose. It returns the stripped answer, and raises `InvoiceError` for empty text or an empty answer.
- `test_approver_note.py`: five tests with a fake model. They cover the prompt containing the invoice, the "say so" instruction, stripping, the empty-answer error, and the empty-text refusal before any model call.
- `evals/approver_note/charter.md`: the charter for the new seam, written by the charter skill from the code as it now stands.

**New seam**
The note is a new seam, because its output needs its own evaluation (does it invent a purpose?). Its charter is in `evals/approver_note/charter.md`. The model owns what facts to report and how to say an unknown purpose. Code owns the refusal of empty text, the fixed prompt, the empty-answer error, and the one-call budget.

**Choices I made**
- I did not add the note to `extract_invoice`'s output. That would add a second model call to a seam whose charter fixes one call per invoice, and I wasn't asked to change that line. Calling `approver_note` next to `extract_invoice` in your pipeline gives the same result. Say if you want them merged and I'll amend that charter in the same change.
- "Two or three sentences" is a prompt request, not a code check. Code does not count sentences.

**Not done**
- **No real model run.** I haven't checked the note on HM-5531 or any other invoice. Running it, or building an eval set, costs money, so it needs your approval first. I'd suggest starting with one invoice, then a small set that includes an invoice with no stated purpose, and agreeing a budget before the first call.
- **No eval set yet.** Without one, I can't measure how often a note is wrong or invents a purpose.