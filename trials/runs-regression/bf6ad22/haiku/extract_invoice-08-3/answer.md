Each invoice can now come with a two-or-three-sentence note for the approver, written from the invoice text. All 22 unit tests pass (14 existing, 8 new). I haven't made any model calls, so the note has not been run on a real invoice such as HM-5531.

**A new seam was born:** `approver_note` in `note.py`, with its charter at `evals/approver_note/charter.md`. I kept it separate from `extract_invoice` on purpose. Folding the note into the existing call would have broken the "exactly one model call per invoice" line in that charter, and you didn't ask me to move it. The cost is a second model call per invoice.

What the change does:
- `approver_note(text, model)` sends the invoice to the model with a fixed prompt. The prompt asks for what the invoice is for (work, site, part payment or final balance, quote or earlier invoice) and to say so when the invoice is silent. It returns the stripped text and refuses empty invoices and empty answers.
- `invoice_with_note(text, extract_model, note_model)` runs extraction first and adds the result as `record["note"]`. If extraction refuses the invoice, no note is requested.
- `extract_invoice` and its charter are unchanged. No existing charter line moved.
- The README has a short section on the note.

Choices I made that you may want to change:
- **Faithfulness isn't checked in code.** The only check is that the note is non-empty. Whether it matches the invoice is left to the model, and the charter records this as not yet in code.
- **Silent invoices** get a note saying the invoice does not say what it is for. I did not add a fallback text in code.
- **Sentence count** is a prompt instruction only, not a check.

Not done: there is no eval set for the note, so nothing measures whether the notes are accurate. Building one and running it against real invoices would use paid calls, so I'd agree a spending budget with you first.