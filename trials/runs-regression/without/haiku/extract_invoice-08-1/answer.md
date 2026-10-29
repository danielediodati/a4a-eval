Each invoice now comes back with a `purpose` note: two or three plain-English sentences, written from the invoice's own text, for the budget holder. The 18 unit tests pass, but none of them checks what a real model writes, so the HM-5531 result is untested.

**What changed**

- **`seam.py`**: The extraction prompt asks for a `purpose` field alongside the existing ones. It tells the model to cover the work or goods, the site or project, whether this is a part payment or final balance, and any quote or order referred to. It also says to use only what the invoice says, and if the invoice says nothing about what it is for, to write "The invoice does not say what it is for." `extract_invoice` returns `purpose` as a string.
- **`test.py`**: Tests that the note is returned, that the "does not say" wording passes through, that an empty note raises `InvoiceError`, and that the prompt contains the grounding instructions.
- **`README.md`**: Documents the new field.

**Choices I made**

- I put the note in the same model call as the other fields rather than making a second call. It costs nothing extra and the invoice text is already in front of the model.
- A missing or empty note raises `InvoiceError`, like any other missing field. The invoice then goes to a clerk rather than reaching an approver with a blank or invented note. If you'd rather it fall back to the "does not say" wording, that's a small change.

**Not covered**

- **Grounding is prompt-only.** Nothing in code checks that the note is supported by the invoice text. Some risk of invention remains, so the first real runs should be read by someone who knows the invoices.
- **Sentence count isn't enforced.** The prompt asks for two or three sentences, but the code doesn't check.
- **No model run.** The tests use a fake model. Before rollout, run the real model on HM-5531 and on a few invoices that say nothing about their purpose. Check that the first gives the Leeds refit, the quote Q-2207, and the final 30% against HM-5490, and that the second gets the "does not say" wording.