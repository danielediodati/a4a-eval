I haven't changed any code. The fix you asked for would move a charter line you didn't name, so I'm stopping to ask which way to go.

**Where the swap happens:** the charter (`evals/extract_invoice/charter.md`) lists "converting dates written as '02/10/26' into YYYY-MM-DD" as **free**. The model decides whether a slash date is day-first or month-first, and code only checks that the result parses. `05/08/2026` came back as 8 May because the model chose the US reading. Code then accepted it because 2026-05-08 is a valid date. Nothing in the pipeline can tell the two readings apart.

**The baseline:** the 14 existing unit tests pass. I haven't run the model on the Brightwell invoice, since that's a paid call and needs your approval and a budget first.

**Options, each moving a different line:**

1. **Code decides slash dates by supplier country.** This moves the date line from free to constrained. Brightwell would come out as 5 August every time. It needs a maintained list of supplier countries, and that list becomes a closed menu you have to keep current.
2. **Code refuses ambiguous slash dates.** Any `dd/mm` date where both parts are 12 or less goes to a clerk instead of the ledger. This is the safe option for "no guessed date," and it moves the same free line. It would send a lot of invoices to clerks, including many that are already correct.
3. **Flag the record as ambiguous instead of refusing it.** Code checks the raw invoice text for an ambiguous slash date and marks the record, so a clerk sees it. This leaves the model's date in place. It adds an output field and a code check the charter doesn't describe, so the charter's "code only checks the result parses" line would need amending. That amendment needs your agreement.
4. **Change the prompt** to tell the model to check the supplier's country. The prompt is a constrained line (a fixed template, exact), so this moves it too. It doesn't guarantee the model gets it right, and it can't be verified without paid runs.

**My recommendation:** option 2 for the ledger, since it stops guessed dates from getting in at all and can't be talked around by the model. Option 1 is more precise but needs a list you'd have to maintain. I'd add option 3 only if you want the model's readings kept for clerks to see.

Which option do you want? If you pick one, I'll make that change, amend the charter line with your reason, and list the existing tests and the new ones. Any run of the model on real invoices needs your approval and a total budget for this ticket first.