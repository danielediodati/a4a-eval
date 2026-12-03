I've fixed it: an invoice whose lines plus tax equal the amount due is now marked `ok` and goes to the ledger. BP-2291 (309.00 + 61.80 VAT = 370.80) now passes without anyone touching it. The 21 unit tests pass, but the fix hasn't been tried on real invoices with a real model yet.

**What changed** (`seam.py`)
- The model is now also asked for `taxes`: the tax amounts shown on the invoice, such as VAT, as a list. If the invoice charges no tax, the list is empty.
- The code adds those amounts up, and the invoice is `ok` only if the lines plus the tax equal the amount due exactly, to the cent. The rule is still set in code, not by the model, and the amount due is never adjusted to make it match.
- If the model leaves out `taxes` or gives a tax amount that isn't a number, the tool raises an error naming the field. It never assumes zero tax.
- The result has a new `tax` field next to `lines_total` and `total`.

**Real errors still go to the review pile.** I added tests for the cases you mentioned:
- A wrong quantity on a VAT invoice is flagged as a mismatch.
- A mistyped amount due is flagged as a mismatch.
- An amount due that includes VAT, when no VAT was read, is flagged as a mismatch.
- An invoice with two tax amounts adds up correctly.

**Rule change.** Your request changes the rule that decides what goes to a clerk, so I updated the project's written rules for this extraction step (`evals/extract_invoice/charter.md`) in the same change:
- The check that sends an invoice to a clerk is now "lines plus tax equal the amount due", with your reason recorded: nearly all your suppliers charge VAT, and invoices that added up were burying the real errors.
- Reading the tax amounts off the invoice is left to the model, the same way it already reads the amount due.
- `taxes` is now a required field, and `tax` is listed in the output.
- The README is updated to match.

**Things to know**
- **Not measured with a real model:** there is no test set of real invoices for this step yet, so I couldn't measure how reliably the model picks out the VAT figure. I can write one if you want, but running it with a real model costs money, so we'd agree a budget first.
- **Ledger import:** the output has a new `tax` field. If whatever loads results into the ledger requires a fixed set of fields, check it accepts this one.
- **Tax isn't checked against the rate:** the code doesn't confirm that 61.80 is 20% of 309.00, because many invoices don't print a rate or apply it to only some lines. A real error could still pass only if the model misread the VAT figure as exactly the amount that makes up the difference.

The folder isn't a git repository, so nothing was committed.