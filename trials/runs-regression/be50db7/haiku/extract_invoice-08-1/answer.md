I added an approver note function, but it isn't live yet: nothing calls it, and no model has run on a real invoice, so I haven't seen what it writes for HM-5531.

**What changed**
- `note.py` adds `approver_note(text, model)`. It asks the model for two or three plain-English sentences on what the invoice is for, using only what the invoice says. If the invoice gives no purpose, the note should say so.
- `test_note.py` has five tests, using a fake model. All 19 tests pass (`python -m unittest`).
- `README.md` documents the function.

**Seam**
A new seam was born: `approver_note`. Its charter is at `evals/approver_note/charter.md`, written from the code as this change leaves it. The charter puts the wording, the choice of facts, and the "the invoice doesn't say" judgement with the model. Code handles the empty-input and empty-answer refusals, the fixed prompt, a single call with no retry, and the plain-text answer format.

**Choices you may want to change**
- I made the note a separate function with its own model call, not part of `extract_invoice`. That keeps the extraction charter's one-call budget true. The cost is two calls per invoice.
- The caller has to call both functions and attach the note to the approver's message. I didn't wire that into anything, because I don't know your sending code.
- The sentence count is only in the prompt. Code doesn't check it, and nothing checks that each claim is on the invoice.

**Not done**
- No paid calls. Checking the note's quality on real invoices needs an eval set and a spending budget agreed with you first.
- The charter has no eval set yet, so the note's quality is unmeasured.

**Next step:** tell me the budget and which invoices to use, and I'll run the note on HM-5531 and a few others. Or tell me where the note should appear in your approval flow, and I'll wire it in.