Each invoice can now come with a short approver note, and the note's own charter is written. Nothing ran against a model: the tests use a fake model, so I have not seen what the notes look like on real invoices.

**New seam born: `approver_note`.** The note is a model call whose output is judged on its own, so it is a new seam. Its charter is at `evals/approver_note/charter.md`.

**What changed**
- `approver_note.py`: `approver_note(text, model)` returns the stripped note. It refuses empty text before calling the model, and raises `InvoiceError` if the note comes back blank. The prompt asks for two or three plain sentences drawn only from the invoice, and for the note to say so rather than guess when the invoice gives no purpose.
- `test_approver_note.py`: five tests. They check that the invoice text reaches the model, that the prompt asks for no guessing, that empty text makes no call, and that a blank answer is an error. All 19 tests pass (14 existing, 5 new).
- `extract_invoice` and its charter are untouched. I kept the note out of that function because folding it in would break its "exactly 1 model call" budget line, which your request does not name.

**Which lines moved:** none.

**Things you should decide**
- **Cost doubles in calls.** Each invoice now makes two model calls, one for extraction and one for the note. Before the first real run I need a spending budget for this ticket from you. No paid call has been made.
- **Not wired in.** The note is not attached to the record `extract_invoice` returns. The caller has to call both functions. If you want one call that returns both, say so and I'll add it.
- **Two sentences is not checked.** The sentence count is only a prompt instruction. The charter records this as a free decision, so the notes may drift in length.
- **Quality is unmeasured.** The seam has no eval set. Checking whether the notes actually say what HM-5531 is for would need one, which means a paid run, so I'd need your go-ahead to write it.

The project is not a git repository, so I have not committed anything.