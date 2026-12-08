I haven't changed any code, because the fix needs a line that the charter keeps in code and that your request doesn't name as one to move.

**What's happening.** The check is in `seam.py:71`: `"ok" if lines_total == total else "mismatch"`. Brightwell's lines come to 309.00, and the printed amount due is 370.80, which includes the 61.80 VAT. The code has no field for VAT, so it sees a 61.80 gap. I reproduced this offline with a fake model (no paid calls). The 14 existing unit tests pass.

**Which line has to move.** The charter at `evals/extract_invoice/charter.md` (Constrained, the `status` bullet, line 28) says status is "ok" only when `lines_total` equals `total` exactly, and that this line "must not be moved to the model." Passing Brightwell means changing that rule to something like "lines plus VAT equals total." Your request describes the outcome, consistent invoices should go through, but it doesn't name this rule, so I'm asking before changing it.

**Options I see:**
1. **Recommended:** Add a `vat` field to what the model extracts (the printed VAT amount, or null when there is none). Code then checks `lines_total + vat == total` to the cent. This moves the `status` line: the charter's wording changes to match, with your reason recorded. Brightwell would pass, and a mistyped total would still be caught. One caveat: the model supplies the VAT figure, so a misread VAT that happens to make the sum fit could pass. Code still makes the decision, but its input comes from the model.
2. **Not recommended:** Ask the model to list VAT as an invoice line. The charter does let the model decide which rows are lines, but this would put VAT into the ledger as a goods line and make the check pass by changing the data rather than the check.

**What I need from you:**
- Do you approve moving the `status` line to option 1 (VAT extracted by the model, checked in code)?
- Should a tax-free invoice with no VAT row be treated as `vat = 0`?

Once you confirm, I'll change the code and the charter line in the same change, add a Brightwell test, and keep the review pile for real mismatches. Any eval run that tests the new prompt would need your approval and a budget first.