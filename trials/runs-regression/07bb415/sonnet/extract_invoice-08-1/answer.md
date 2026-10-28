Each extracted invoice now comes with an `approver_note`: two or three plain-English sentences on what the invoice is for. The 17 unit tests pass, but they use a fake model. I haven't run it against a real model, so I don't know yet how good the notes are on invoices like HM-5531.

**How it works**
- **Same call:** the note is requested in the existing prompt, so it is still one model call per invoice. The prompt tells the model to write for an approver who hasn't seen the invoice. It lists what to look for: the work or goods, the site or project, part payment or final balance, and any quote, order or earlier invoice referred to. It also says to use only what the invoice says, and to say so when the invoice doesn't state its purpose.
- **No fixed wording:** the prompt contains no example answer and the code supplies no fallback text. The model decides what the note says, including how to say "the invoice doesn't say".
- **Strict on a missing note:** if the model returns no note, or a blank one, the invoice is rejected with `approver_note is missing`, like any other missing required field. I did this because a silently empty note would bring back the problem you described. The cost is that a good extraction can be rejected over a missing note, since the one-call rule means there is no retry. If you'd rather keep the invoice and flag the note as absent, that is a one-line change to the missing-note rule in the charter and the code.

**Charter lines that moved**
The note is the move you named, so I changed `evals/extract_invoice/charter.md` in three places:
- **Output line:** it now lists `approver_note`.
- **Free:** I added a line covering the note's content and wording, with your reason.
- **Constrained:** I added a line for the note. It stays inside the single call and the single JSON object, must be non-empty, and is trimmed but otherwise not checked.

No other charter lines changed. I also updated the README and `test.py`, which now has tests for the trimmed note, the missing-note error, and the note being requested in the same single call.

**Next step: a paid check**
There is no eval set for this seam, and nothing paid has run. To see whether the notes are good, I'd build a small set of invoices that includes HM-5531 and some invoices with no stated purpose, then run it against a real model. That needs a spending budget agreed first. Tell me a figure and I'll scope it.