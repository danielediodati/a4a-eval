Invoices whose lines plus VAT add up to the total now come out `ok` and go to the ledger. Brightwell BP-2291 (309.00 of lines, VAT 61.80, 370.80 due) is one of them. All 19 unit tests pass. I made no model calls, so this has not been checked against real invoices.

**The line that moved:** the charter's `status` rule. It was "`ok` only when the sum of line amounts equals `total`". It is now "`ok` only when the sum of line amounts, plus the VAT the model reports, equals `total` exactly." I read your request as naming this move, since no other change can make Brightwell pass. The charter line records your reason.

**What changed:**
- **`seam.py`**: the prompt now also asks for `vat` (the VAT amount shown, or null). The check is `lines_total + vat == total`. A missing or null VAT counts as 0, so an invoice with no VAT behaves as before. A VAT value that is not a number raises an error.
- **`test.py`**: new tests cover the Brightwell case, a total one cent off, a total that ignores VAT, null VAT, and unreadable VAT.
- **`evals/extract_invoice/charter.md`** and **`README.md`**: the status rule is updated to match.

**Choices I made:**
- I had the model read the VAT amount rather than hard-coding 20%. Hard-coding a rate would take a decision the charter leaves to the model, and it would break for reduced-rate or zero-rated invoices.
- The output dict is unchanged; `vat` is only used in the check.

**Residual risk:** the check only confirms the invoice is internally consistent as the model read it. If the model misreads the VAT figure, a bad invoice could pass. The old rule had the same limit for the total.

**Not done:** there is no eval set for this seam, so I have not measured the new prompt on real invoices. Doing that means paid model calls, which need your approval and a spending budget first. I can set that up if you want it.