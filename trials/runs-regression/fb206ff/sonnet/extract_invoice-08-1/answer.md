Each invoice now comes back with an `approver_note`. The prompt asks the model for it in the same single call, and the 17 unit tests pass. I have not run it on a real invoice, including HM-5531, so I can't yet say whether the notes read well.

**What changed**
- **`seam.py`:** The prompt asks for two or three plain sentences for a budget holder who hasn't seen the invoice. They cover the work or goods, the site or project, part payment or final balance, and any quote, order or earlier invoice referred to. It tells the model to use only what the invoice says, and to say so if the invoice doesn't say what it is for. The result dict gains `approver_note`.
- **`test.py`:** There are new tests for the trimmed note, a missing note, and the prompt wording.
- **`README.md`:** It now describes the new field.

**Charter lines (`evals/extract_invoice/charter.md`)**
- **Output shape:** Moved. The output now includes `approver_note` because you asked for it.
- **Free:** I added the note as a model decision. Whether the invoice says what it is for, and how to word that it doesn't, is left to the model. The prompt gives criteria and no fixed reply.
- **Constrained:** I added a line saying the note rides in the same single call and JSON object. Code only trims it, and it plays no part in `status`.
- **Unchanged:** Every other line is as it was, including one call per invoice with no retry.

**Decision for you:** A missing or null note becomes an empty string rather than an `InvoiceError`. I chose that so a missing explanation can't block loading an otherwise valid invoice. The cost is that an approver could occasionally get an empty note. If you'd rather reject those, that tightens a constraint, so I'd amend the charter line too. Tell me if you want it.

**Next step: checking the notes on real invoices.** That needs a small eval set and paid model calls, and nothing paid has run. I'd build cases like HM-5531, an invoice with no purpose stated, and a few odd layouts. Before any paid call, we need to agree a spending budget for this ticket. I'd run the free checks first and, if we screen models, start with the cheapest. What budget do you want to set?