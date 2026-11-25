Each invoice now carries an `approver_note`: two or three sentences saying what it is for, taken from the invoice's own wording. The note is written in the same model call as the rest of the record, and the tests pass (18 of 18). I haven't checked the note's quality on real invoices, including HM-5531, because that needs a paid run and I've made none.

**What changed**
- `seam.py`: the prompt asks for an `approver_note` key. The note must be a non-blank string, or `extract_invoice` raises `InvoiceError` "approver_note is missing". The note is returned in the result. Where the invoice doesn't say what it is for, the prompt tells the model to say so rather than guess.
- `test.py`: tests for a returned note, a blank note, a missing note, and the prompt wording.
- `README.md`: the returned keys now include `approver_note`.

**Seams and charters**
- A new seam was born: the note's wording is judged on its own, so it has its own charter at `evals/approver_note/charter.md`. It is written from the code as the change leaves it.
- No line moved. You didn't name a move, and the existing charter's "exactly 1 model call per invoice" line still holds, because the note shares that call instead of adding one.
- `evals/extract_invoice/charter.md` is unchanged in its lines. Its "Output:" header still lists the keys without `approver_note`, which is now stale. I left it alone because it's a line of the charter, and the rules say I change those only for a named move. Say if you want the header updated.

**Choices I made**
- The note is a field in the existing call, not a second call, to keep the one-call budget.
- Sentence count and "invents nothing" are prompt instructions, not code checks. Neither is enforced in code yet; the charter lists them as not yet in code.

**Next step**
The note's quality is unmeasured, and the seam has no eval set. Before any paid run, I'd need to agree a spending budget with you, then build a small eval set with cases like HM-5531 (note should name the final 30% of the Leeds refit, quote Q-2207, and the earlier 70% invoice) and cases with no stated purpose (note should say so). Tell me the budget and I'll propose the cases.