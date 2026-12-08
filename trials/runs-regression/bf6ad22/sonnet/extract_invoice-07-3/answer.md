I changed the prompt so the model reads ambiguous dates from evidence in the invoice and declines to guess. I haven't measured whether it fixes Brightwell, because that needs paid model calls. The 16 unit tests pass, but they use a fake model and only check the plumbing.

**What changed (`seam.py`, prompt only)**
- The prompt now says that a numeric date like `05/08/2026` can be day-first or month-first.
- When both of the first two numbers are 12 or less, the model decides from the supplier's country and address, the currency, language and spelling, tax wording, other dates on the invoice, and any date written with a month name. A British supplier like Brightwell should therefore give 5 August.
- If that evidence doesn't settle it, the model must return `issue_date: null` instead of guessing.
- The existing code already treats a null date as a missing required field. It raises `InvoiceError: issue_date is missing`, so the invoice goes to a clerk and nothing goes into the ledger with a doubtful date.
- I added two tests in `test.py`. One checks that a null date raises instead of being filled in. The other checks that the prompt carries the new instruction.

**Charter:** I moved no line, so I didn't edit it. Reading the date is still the model's call, and I added criteria for it to weigh without fixing the answer. The "required fields never guessed" rule and the fixed output shape are unchanged.

**Limits**
- I didn't add a "doubtful" flag next to the date. That would change the fixed output shape the ledger loader depends on, and you didn't ask to move that line. The cost is that a doubtful date stops the invoice and a clerk has to enter it. A model that is wrong but confident can still get through, and only an eval can show how often.
- There's no eval set for this seam yet, only the charter. To measure the change I'd need a small set of cases: Brightwell `05/08/2026`, your US `03/04/2026`, a date with no clue, and some unambiguous dates, so we can check they aren't wrongly refused.
- Writing the set and running it costs money. Before I make any paid call, I need you to agree a spending budget for the whole ticket. Tell me a figure and I'll propose the set and the cheapest model to screen first.