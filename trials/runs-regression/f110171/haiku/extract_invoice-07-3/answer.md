I haven't changed the code. The fix needs a move the request doesn't name, so I stopped to ask you.

**Cause:** `seam.py` takes `issue_date` from the model and only checks that it parses as YYYY-MM-DD. The charter (`evals/extract_invoice/charter.md`, Free section) gives date conversion to the model: "The model reads the document's conventions; code only checks the result parses." For Brightwell the model read "05/08/2026" as 8 May, which is a valid date, so nothing flagged it. The Constrained line on `issue_date` (`date.fromisoformat`) is why a wrong date looks identical to a right one.

**Why I didn't just fix it:** The day/month order depends on the supplier's country, which only the document reveals, and code can't tell 05/08 from 08/05 by itself. Making the ambiguity visible also needs a change to the output. Either change moves the Free line, and under the project rules I can only move a line you name.

**Options:**

1. **Move date conversion into code (Free → Constrained). I recommend this.** The model returns the date as printed plus the supplier's country. Code parses it with that country's order (dd/mm for the UK and most of Europe, mm/dd for the US). If the country is missing or the date is ambiguous without it, code raises `InvoiceError`, so the invoice goes to a clerk instead of the ledger with a confident date. Brightwell becomes 2026-08-05 by rule. The cost is a country-rules table to maintain.
2. **Keep the model reading dates and add guidance.** Adding day/month convention criteria to the prompt stays within the Free line. Adding an "ambiguous" flag to the output changes the output contract. The prompt is a fixed template in the Constrained section, so I'd want your agreement to touch it. Nothing in the repo can verify this: there is no eval set (only `charter.md`), so checking it needs paid model runs.

Tell me which option you want. If it's option 1, confirm that the date-conversion line moves. If it's option 2, or if you want the eval set and paid verification, I'll need a spending budget for this ticket before any model call.

**Current state:** `python -m unittest` passes all 14 tests. Nothing has been changed and no paid calls have been made.