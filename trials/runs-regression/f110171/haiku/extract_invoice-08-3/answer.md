Every invoice now comes back with an `approver_note` field: two or three sentences saying what the invoice is for, drawn from the invoice's own text. The free local tests pass (17 of 17, using a fake model). I have not made any paid model call, so I have not checked what the real model writes, including for HM-5531.

**A new seam was born: the approver note.** Its output is judged on its own (is it faithful, and does it say so when the invoice is silent), so it gets its own charter at `evals/approver_note/charter.md`, written from the code as it now stands.

**How it works**
- The note comes from the same single model call that extracts the other fields, so there is no extra call per invoice. The prompt grows by the note's instructions, and each answer is a little longer.
- The prompt asks for the work or goods, the site or project, whether it is a part payment or final balance, and any quote or order it refers to. It tells the model to say so if the invoice does not state what it is for, and not to guess.
- The note is required, like the other fields. If the model returns none, the invoice is refused with "approver_note is missing" rather than given a placeholder. That means an invoice with no note will not reach the ledger, so tell me if you would rather it went through with a flag.

**What I did not change**
- The `extract_invoice` charter is untouched. Its "Output" line does not list `approver_note` yet, and its "Required fields" line does not include it either. Its call-count line still holds, since the note shares the call. You may want those two lines updated.
- No line moved. You asked for a note, not for any change to what the code or model decides, so the existing lines stayed where they were.

**Not yet in code:** "two or three sentences" and "don't guess" are prompt instructions only. Nothing checks sentence count or whether the facts appear on the invoice. The charter records this.

**Next step, needs your approval:** measuring whether the model writes good notes takes paid calls, so I have not started it. Before I run an eval, I need a spending budget for this ticket. Tell me the cap and I'll show the running total against it for each approval request. A small set that includes HM-5531 and some invoices with no stated purpose would be a reasonable start.