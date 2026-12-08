I haven't changed anything yet. The request needs a change to a line the charter fixes in code, so I'm stopping to ask you before I make it.

**What's wrong:** The tool checks the lines against the amount due, but the amount due includes VAT. For Brightwell, the lines come to 309.00 and the amount due is 370.80, so `status` is `mismatch`. I reproduced this with the Brightwell figures and a fake model (no model call). The 14 existing unit tests pass, but none covers an invoice with VAT.

**The line that has to move:** `seam.py:71` sets `status` to `ok` only when `lines_total == total` in cents. The charter (`evals/extract_invoice/charter.md`, the status bullet under Constrained) says this stays in code and must not be loosened. Making VAT-inclusive invoices pass means the check has to know the VAT amount, so that rule has to change.

**Options:**

1. **Recommended:** Have the model also report the VAT amount as printed (for example a `vat` key). Code then checks `lines_total + vat == total` exactly in cents, with no tolerance, and `status` stays in code. This changes the status rule, so I would amend that charter line and the Free line on tax, with your reason. It also changes the prompt, which needs an eval measurement before it is trusted, and that run is paid.
2. **Not recommended:** Tell the model to put VAT in as a line item. That turns the charter's free decision about which rows are lines into a dictated one, and the model could still get it wrong.

**Before I proceed with option 1, I need from you:**
- Confirmation that you want the status rule moved as described, so I can amend the charter.
- A spending budget for the whole ticket, covering any eval or trial runs, since those cost money and I won't run them without your approval.

Invoices without VAT should keep working as they do now. Tell me which option you want and the budget, and I'll make the code and charter changes and run the free tests first.