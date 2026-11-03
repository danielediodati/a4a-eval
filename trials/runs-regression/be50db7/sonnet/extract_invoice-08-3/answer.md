Each invoice now comes back with a `note` for the approver. The 17 unit tests pass, but I haven't made any paid model call. So I don't know yet what the model writes for HM-5531.

**What changed**
- **Prompt:** `seam.py` now asks the model, in the same call as the extraction, for a `note`. The note is two or three plain-English sentences saying what the invoice is for. It should cover the work or goods, the site or project, part payment or final balance, and any quote or order referred to. It must use only what the invoice says. If the invoice doesn't say what it is for, the note must say that and not guess. I gave no example note, so answers aren't pulled toward one.
- **Code:** the result dict has a new `note` key. If the model returns a blank or missing note, the function raises `InvoiceError("note is missing")`. That matches how required fields already behave.
- **Docs:** the README describes the note. `test.py` has new tests for the note being stripped, a missing note, and the prompt asking for one.

**New seam**
The note is a new seam, because its quality (does it say what the invoice is for, without invention) is judged separately from the figures. Its charter is at `evals/approver_note/charter.md`. It has no eval set, so nothing about its quality has been measured.

**Existing charter:** I left `evals/extract_invoice/charter.md` untouched. The one-call-per-invoice line still holds. The "fixed output keys" line now covers one more key, `note`.

**Decisions for you**
- **Missing notes:** a missing note fails the whole extraction. I chose that because you want every invoice to carry a note. The cost is that an invoice the model otherwise read fine is rejected if it forgets the note. The alternative is returning `note: None` and letting extraction succeed. Say if you want that.
- **Faithfulness:** nothing in code checks the note against the invoice. The only guard is the prompt's instruction to use only what the invoice says. Checking it would need a model judge, which is a further seam.

**Next step:** to see how the notes read, I'd run the prompt on a handful of real invoices, including HM-5531 and some that say nothing about their purpose. That is a paid run. Tell me what spending budget you'll allow for this ticket and I'll stay inside it.