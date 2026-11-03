I added a separate approver-note step that makes one model call per invoice and returns two or three plain sentences saying what the invoice is for. Local tests pass, but I have not seen what the real model writes for HM-5531, so that still needs checking.

**What changed**
- `note.py`: `approver_note(text, model)` builds the prompt, makes one call, and returns the stripped note. It refuses empty invoice text before calling the model and raises `NoteError` if the answer is empty. The prompt tells the model to use only what the invoice says, to keep the supplier's wording where useful, and to say so when the invoice gives no purpose.
- `test_note.py`: 4 tests using a fake model. They cover the returned note, the invoice text reaching the model in one call, the empty-text refusal, and the empty-answer error. All 18 tests in the project pass with `python -m unittest`.
- `evals/approver_note/charter.md`: the charter for the new seam.

**New seam.** The approver note is a new model output that an approver reads on its own, so it is a new seam, and its charter is in this change. I did not change `extract_invoice`. Its charter pins one call per invoice, so folding the note into that call would have moved a constrained line you did not name. The cost is one extra call per invoice when you want both.

**Lines.** No existing line moved. In the new charter, the wording, the choice of facts, and "say so rather than guess" are free, and the one-call limit, the refusals and the no-cap-on-length rule are constrained. Sentence count is asked of the model and not checked in code.

**Not verified.** No paid call has run. The example note I expect for HM-5531 is only a fixture in the tests, not model output. Whether the model names the final 30% and the earlier HM-5490 invoice, and avoids inventing detail, is untested. The seam has no eval set yet.

**Budget.** To measure it on real invoices I need a spending budget for this ticket. I suggest a small set of invoices, cheapest model first, with a cap I can show you a running total against. Tell me the number of invoices and the cap you want, and whether you want the example invoice included.