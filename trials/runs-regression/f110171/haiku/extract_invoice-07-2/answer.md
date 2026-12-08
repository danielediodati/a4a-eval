I haven't changed any code. The fix needs the one line the charter keeps with the model, and your request doesn't name that move, so I'm stopping to ask.

**What I checked (free, local only)**
- The 14 existing unit tests pass.
- I replayed the Brightwell case offline with a stub model that returns the swapped date `2026-05-08` for an invoice printed "05/08/2026". The seam returned `issue_date 2026-05-08, status ok`. Nothing flags it.
- No paid model calls were made, and no seam or charter was created or changed.

**Why it's stuck**
`evals/extract_invoice/charter.md` lists "Date format as read" under **Free**. The model converts the printed date to ISO, and code only checks that the result is a real calendar date. Code has no way to tell a swapped day and month from a correct one, because it never sees the printed date. Any fix that gets the right day in and flags the uncertain ones has to take the day-versus-month decision out of the model's hands. That moves the line from Free to Constrained. Your request asks for the outcome but doesn't name that move, so I need your go-ahead first.

**Options (each moves the same line)**
1. **Per-supplier convention.** Add the supplier's country (for example from vendor master data) to the prompt or to code. Code reads day-first for GB and most of Europe, month-first for US. Brightwell would come out as 5 August. Cost: every supplier needs a country on file, and this changes the prompt.
2. **Printed date plus code parsing (my recommendation).** The model returns the date as printed, as a new key. Code parses it using the supplier's convention. If the printed date is ambiguous (both parts 12 or less, like 05/08) and no convention is known, the result is marked for review and never shows as `ok`. This keeps guesses out of the ledger path. Cost: a new prompt key, which the charter calls a contract change, and a new status value.
3. **Flag only.** Flag every ambiguous printed date for clerk review and don't pick an order at all. Safest, but clerks would handle every 1–12 day date. This also needs the printed date, so it moves the same line.

**Decision needed from you**
- Which option? I'd go with 2.
- Can the supplier's country be reliably taken from your vendor master data?
- Brightwell's entry is already in the ledger, so it will need a manual correction. I haven't touched that.