I've changed the extraction prompt so the model works out whether the day or the month comes first. When the invoice doesn't settle it, the model now returns no date, so the invoice goes to a clerk instead of the ledger. I haven't checked this against real invoices because there are no test cases for this step yet (more below).

**What changed** (`seam.py`, the prompt only):
- The model is told the issue date must be the day the supplier issued the invoice, and that a date like 05/08/2026 can be written either way round.
- It is told to decide the order from the invoice itself. The clues it weighs are:
  - where the supplier is based (address, phone number, VAT or tax number)
  - the currency
  - any other date on the invoice that is unambiguous or has the month spelled out
  - whether the due date fits the payment terms

  On BP-2304, a UK address, a GBP total and a due date 30 days after 5 August should point to 5 August. On the American invoice, the same clues should give 4 March.
- If the invoice doesn't let it tell the day from the month, the model is told to leave the date blank rather than guess.

**What a clerk sees for a doubtful date:** the extraction already refuses an invoice with no issue date and stops it with the error `issue_date is missing`. So a guessed date never reaches the ledger looking certain. It is stopped with that error and goes to a clerk. Tell your clerks that on these invoices this error means "check which way round the date is", not that the invoice has no date. I added a unit test for this case, and all 15 unit tests pass.

**Fits the existing design:** this step has a charter (`evals/extract_invoice/charter.md`) recording which decisions are left to the model and which are fixed in code. This change gives the model clues to weigh without making the decision for it, and no line in that document moved. A missing date was already handled as an error, and that handling is unchanged.

**Not measured:** there is no set of test cases for this step, so I can't say how often the model now gets the order right or correctly leaves the date blank. If you'd like that, I can write a set covering the BP-2304 and US-supplier cases plus invoices that are genuinely ambiguous. Running it calls the model, which costs money, so we'd agree a budget first. The folder isn't a git repository, so nothing was committed.