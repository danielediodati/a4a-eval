I haven't changed any code yet. The fix needs a decision from you, because the cleanest version moves a line in the seam's charter.

**Where the swap happens:** `seam.py` never sees the printed date. The model reads "05/08/2026" and returns an ISO date, and `date.fromisoformat` only checks that the result is a valid date. So 8 May passes as cleanly as 5 August, and nothing in the code can tell them apart. The charter lists "Date format as read" under **Free**, so the model owns that reading. The existing 14 unit tests pass (`python -m unittest`), but they use a fake model and can't catch this.

**Why I stopped:** Your two requirements need the code to know whether a date was ambiguous, and it can't today. There are two ways to get that:

1. **Model reports the date as printed, plus a flag (recommended).** Add output fields such as the date string exactly as printed and a flag for whether the day and month could be read either way. Code then refuses or sends the invoice to a clerk, the same way `mismatch` already works. This changes the **Constrained** line "Prompt wording and keys" and the output contract, which the ledger depends on, so the new fields need your agreement.
2. **Code takes over the day/month rule.** Code reads the printed string and applies a fixed order. This moves **Date format as read** from Free to Constrained.

I'd avoid deciding the order by supplier country. Your American example, "03/04/2026" meaning 4 March, would be read as 3 April under US convention, so country doesn't determine the format. A rule based on the invoice itself is safer: a first part above 12 forces day-first, and a due date 30 days after the issue date confirms the reading. Either way, I haven't made a paid call, and I won't run any eval without your approval and an agreed budget.

Which option do you want? If it's option 1, I'll add the fields, update the charter's constrained lines with your reason, and add tests for the ambiguous and unambiguous cases.