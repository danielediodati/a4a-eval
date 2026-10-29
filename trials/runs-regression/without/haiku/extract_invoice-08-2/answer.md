Each invoice now comes back with an `approver_note` field: two or three plain sentences saying what the invoice is for, taken from the invoice's own wording. The 17 unit tests pass, but they use a fake model, so I have not checked what a real model writes for HM-5531.

**What changed**

- **`seam.py`**: the extraction prompt asks for `approver_note`. It covers the work or goods, the site or project, whether this is a part payment or final balance, and any quote or order referred to. If the invoice doesn't say what it's for, the note has to say so instead of guessing. The note is returned as a field of the result, and a missing or blank note raises `InvoiceError`, like the other required fields.
- **`test.py`**: three new tests. The note comes back as written, the prompt carries the "say so rather than guess" instruction, and a missing note is an error.
- **`README.md`**: documents the new field.

**Choices you may want to change**

- A missing note fails the whole invoice, so it goes to a clerk rather than the ledger. The alternative is to let the invoice through with a placeholder note. I chose the stricter option because the approver needs the note.
- The "two or three sentences" length is only in the prompt. The code doesn't enforce it.
- The project is not a git repository, so I did not commit anything.

**Still open**

The note is only as good as the model's reading. Nothing in the code checks that it is grounded in the invoice text. Before you rely on it, run `extract_invoice` on the real HM-5531 PDF text with the model you use and confirm the note says it is the final 30% of the Leeds meeting-room refit quoted 2 June, with the first 70% on HM-5490. Then try one invoice with no description to confirm it says so. I can add a check that flags notes which name things absent from the invoice text, if you want one.