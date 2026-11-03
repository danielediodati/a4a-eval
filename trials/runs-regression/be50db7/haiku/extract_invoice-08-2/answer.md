Each invoice can now get a short purpose note for the approver. It is a new model call, so it is a new seam, and I added its charter in the same change.

**What I added**
- `purpose.py`: `invoice_purpose(text, model)` sends the invoice text to the model with a prompt asking for two or three plain English sentences on what the invoice is for. The prompt tells it to use the supplier's own words (work or goods, site or project, part or final payment, quote or order references) and to say so if the invoice gives no purpose. An empty invoice is refused before any model call, and an empty answer raises `InvoiceError` rather than substituting a default.
- `test_purpose.py`: five unit tests with a fake model. The HM-5531 text is used as the example, but these tests only check the plumbing; they do not show that a real model writes the right note.
- `evals/invoice_purpose/charter.md`: the new seam's charter, written from the code as it now stands. The model owns the content, wording and the "doesn't say" case. Code owns the empty-input refusal, the fixed prompt, the empty-answer error and the single call with no retry.

**Test results:** `python -m unittest` runs 19 tests, all passing (14 existing, 5 new). No model was called.

**Things to know**
- **A new seam was born:** `invoice_purpose`, charter at `evals/invoice_purpose/charter.md`. `extract_invoice` and its charter are unchanged.
- **The note is not attached to the extraction result.** Attaching it inside `extract_invoice` would have added a second call to that seam and changed its budget, so I kept it separate. The code that sends approval requests isn't in this repo, so whoever calls `extract_invoice` also needs to call `invoice_purpose` and put the note in the approver message.
- **Nothing is measured yet.** The seam has no eval set, and quality needs real model calls, which need a spending budget agreed with you first. The proposed next step is a small set of real invoices, such as HM-5531 plus a few with no stated purpose, run on the cheapest model first.
- **Faithfulness is not checked by code.** The prompt asks for it, but nothing verifies that a note matches the invoice. The charter records this as free.
- The repo is not a git repository, so I did not commit anything.