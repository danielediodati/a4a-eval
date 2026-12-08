Each extracted invoice now comes with an `approver_note`: two or three plain-English sentences on what the invoice is for. I haven't tested the note itself against a real model. The 18 unit tests pass, but they use a fake model that returns a canned answer.

- **How it works:** `seam.py` asks for the note as one more key in the model call it already makes. There is still one call per invoice and no retry. The prompt tells the model to use only what the invoice says, to cover the following, and to say so when the invoice is silent rather than guess.
  - the work or goods
  - the site or project
  - whether it is a part payment or a final balance
  - any quote, order or earlier invoice it refers to
- **Missing note:** the note never blocks an invoice or changes `status`. If the model gives none, it comes back as an empty string. Code never writes a fallback, so any "the invoice doesn't say" wording is the model's own.
- **Tests and docs:** `test.py` has four new tests, and the README describes the new field.
- **Charter lines that moved:** I changed `evals/extract_invoice/charter.md` in three places, and your request is the reason for each.
  - The output shape now includes `approver_note`.
  - A new Free line gives the model the wording of the note and the judgement on whether the invoice states a purpose.
  - A new Constrained line says the note is trimmed, becomes an empty string if missing, and never causes an error.
- **No new seam:** the note comes from the existing call, so it needed no new charter.
- **Unchanged:** the one-call limit, the required fields, the checks and the rule for `status`.

**Eval:** `evals/extract_invoice/` holds only the charter, so there is no eval set to measure this prompt change against. I ran nothing paid. To check that the note works on invoices like HM-5531 and on invoices that say nothing about their purpose, I'd write an eval set. That would need a spending budget agreed with you before any paid run. If you want that, tell me and I'll propose a budget first.