I've fixed it: an invoice now goes to the ledger when its lines plus its tax equal the amount due. BP-2291 (309.00 + 61.80 VAT = 370.80) now comes out as `ok`.

**What changed**
- **What the model reads (`seam.py`)**: the model now also reports any taxes charged on top of the lines, each with a description, rate and amount. It has to give an empty list when there is no tax, so a missing answer is never quietly treated as "no VAT".
- **The check**: the arithmetic stays in code, not with the model. Tax amounts are rounded to cents and added up, and an invoice is `ok` only if lines + tax equals the amount due exactly, to the cent. Anything else still goes to a clerk with all the figures shown, including the new `taxes` and `tax_total`.
- **Tests**: I added cases for BP-2291 (passes), a mistyped total with VAT (goes to a clerk), a total that includes VAT but no VAT reported (goes to a clerk), several VAT rates, and missing tax data (raises an error). All 20 tests pass.

**The rule that moved**
The project's rules file (`evals/extract_invoice/charter.md`) records which decisions belong to code and which to the model. In it, the **Status** line went from "`ok` only if `lines_total == total`" to "`ok` only if `lines_total + tax_total == total`", with your reason recorded. I also updated the output, required-fields and arithmetic lines to cover taxes, added "which text is a tax" to the decisions the model makes, and updated the README to match.

**Still open**
1. **This has only been checked against canned model answers, not the real model.** The instructions to the model changed, so its answers on real invoices may differ. There is no saved set of real test invoices yet. Checking against the real model costs money, so I haven't run it. If you'd like me to, I'll first agree a spending limit with you, then build a small set of real invoices (with VAT, without VAT, and with genuine errors) and run it.
2. **The VAT rate isn't checked against the VAT amount.** If an invoice shows 20% VAT on 309.00 as 60.80 and adds the total up from that wrong figure, it will still pass. I left this out because invoices with more than one VAT rate don't always show which lines each rate applies to. If you want this caught, I can add the check for invoices with a single VAT rate.