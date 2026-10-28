Each extracted invoice now comes with a `purpose` note, but I haven't checked what the model writes, because that needs paid runs I haven't started. The unit tests pass (17), and they cover the code around the note only.

**What changed**
- **Prompt (`seam.py`):** it now asks for a `purpose` field. The field is a two-or-three-sentence note for the budget holder, built only from what the invoice says. It covers the work or goods, the site or project, and whether it's a part payment, deposit or final balance. It also covers any quote, order or earlier invoice referred to. If the invoice doesn't say what it is for, the model is told to say so and not guess. The prompt gives no fixed wording and no HM-5531 example.
- **Code:** `purpose` is returned trimmed. If it's missing, it comes back as an empty string. It never rejects an invoice and never affects `status`, so a missing note can't hold up ledger loading.
- **`test.py`, `README.md`:** tests and docs updated to match.

**Charter (`evals/extract_invoice/charter.md`)**
- **Line moved:** the output shape, which gains the `purpose` key. That is the move you named.
- **Lines added:** the note's wording and content are listed as free, and the empty-string rule as constrained. Both are new lines for the new field.
- **Lines unchanged:** the one-call rule is kept. The note comes from the same call, so it's part of this seam and not a new one.

**Paid check not yet run**
- **Missing eval set:** there is no eval set for this seam yet, so I haven't measured whether the notes are faithful and don't invent a purpose. The HM-5531 invoice would be a good first case. Add invoices that say nothing about their purpose, to test the "say so" behaviour.
- **Budget:** a small run would be a handful of invoices, one call each, on the cheapest model first. What budget would you like for this ticket? Nothing paid runs until you agree a figure.