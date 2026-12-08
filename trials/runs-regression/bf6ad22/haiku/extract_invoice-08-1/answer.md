I added the approver note as a separate function, `approver_note(text, model)`, in `approver_note.py`. It makes one model call per invoice and returns two or three plain sentences. The 20 unit tests pass, but nothing has been checked against a real model yet.

**New seam, with its charter:** the note is a new stochastic seam, since its output is judged on its own. Its charter is at `evals/approver_note/charter.md`.

**Why it's separate:** I kept it out of `extract_invoice`. Folding it in would add a second call to that seam and break its "1 model call per invoice" budget line, which you didn't ask me to change. Your AP tool calls both functions, so an invoice that gets both costs two calls. `extract_invoice` and its charter are unchanged.

**What the prompt asks for:** two or three plain English sentences saying what the work or goods are, the site or project, whether it's a part payment or final balance, and any quote or order it refers to. It says to use only what the invoice states, and to say so instead of guessing when the invoice doesn't say what it's for.

**What code enforces:**
- Empty invoice text is refused before the model is called.
- An empty answer raises `InvoiceError`.
- The model is called once, with no retry.

**What code does not enforce:** that the note is grounded in the invoice, and that it is two or three sentences. Grounding is left to the prompt and has to be judged by evals. I did not add a sentence-count check, since it would cut useful notes.

**Not done:**
- I haven't run the note on HM-5531 or any other invoice. That needs a paid call, so it needs your approval and an agreed budget first.
- I haven't written an eval set for this seam, since you didn't ask for one.
- Bash was denied once early on, but `python -m unittest` ran fine later, so the tests ran.

Once you approve a budget, I'd run the note on HM-5531 and a few invoices that state no purpose, to see whether it reports the 30% final balance and says so when the purpose is missing.