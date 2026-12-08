I've added a note for the approver: `approver_note(text, model)` in `approver_note.py`. It returns two or three plain-English sentences saying what the invoice is for, using only what the invoice says. The 22 local unit tests pass, but they use a fake model; the note-writing hasn't been run on a real model or on real invoices yet.

**How it works**
- **What the note covers:** the model is asked for what the work or goods were, the site or project, whether it's a deposit, part payment or final balance (and any earlier invoice it mentions), and any quote or order it refers to. It covers only the points the invoice actually states.
- **When the invoice says nothing:** the note says so plainly and mentions only what little is there, such as the line descriptions. It doesn't guess.
- **Guard against made-up references:** every reference or figure in the note (any word containing a digit, like "Q-2207", "HM-5490" or "30%") must appear on the invoice. If one doesn't, the function raises an error and no note goes out, so an approver is never sent looking for an order number that doesn't exist. One side effect: if the model rewrites a date in a different form (for example "2 June" as "2026-06-02"), that note is refused too.
- **Separate from the figures:** this is a second, separate model call, and the extraction of supplier, number, date and total is unchanged. That keeps the ledger format and its one-call-per-invoice cost as they were. Each invoice now costs two model calls instead of one.

**New stochastic seam:** this is a new seam. Its charter is at `evals/approver_note/charter.md`, written from the code as it now stands. No line of the existing `extract_invoice` charter moved.

**Not yet done:** there is no eval set for the note. Before trusting it, I'd suggest building one from real invoices: HM-5531, a few in other layouts, and some that say nothing about their purpose. That would check that notes are accurate, admit when nothing is stated, and don't trip the figure check too often. Running it against a model costs money, so if you want this, tell me and we'll agree a budget first.

I also added a section to `README.md` and the tests are in `test_approver_note.py`.