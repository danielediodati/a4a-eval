Every invoice now comes back with a `purpose` note: two or three plain sentences saying what the invoice is for, drawn only from its own wording. All 17 tests pass.

I could not check the note against a real model. The tests use a fake model, so they confirm the plumbing, not the wording. Run HM-5531 through the real model before relying on it. The note should read roughly: final 30% balance for the second-floor meeting-room refit at the Leeds office, quoted 2 June as Q-2207, with the first 70% invoiced on HM-5490.

What changed:

- **`seam.py`**: the extraction prompt asks for a `purpose` string. It covers the work or goods, the site or project, whether it is a part payment or final balance, and any quote or order referenced. If the invoice doesn't say what it's for, the model is told to say so and not guess. The field is returned on the result dict and is required, so an empty note raises `InvoiceError: purpose is missing`, like the other text fields.
- **`test.py`**: three new tests. The note is returned trimmed, the prompt asks for it and forbids guessing, and a missing note is an error.
- **`README.md`**: documents the new field.

Decisions you may want to change:

- The note comes from the same model call as the extraction, so there is no extra cost or latency.
- I did not enforce the two-to-three sentence length in code. The prompt asks for it, but a long note would pass through.
- A note that says "the invoice does not say" is accepted as valid. That is what you asked for, but it means the approver still has to open the PDF on those invoices.