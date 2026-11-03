Invoices with VAT now pass when their figures are consistent, so the Brightwell invoice (309.00 + 61.80 = 370.80) would go straight to the ledger. The 17 unit tests pass. I haven't run the real model on any invoice, so I haven't checked that it reads the VAT figure correctly.

**What changed**
- **The cause:** the check compared the net line sum (309.00) with the amount due (370.80), so every invoice with VAT looked wrong.
- **The prompt** (`seam.py`) now also asks the model for `tax`, the total VAT charged, or 0 if the invoice shows none.
- **The status check** is now `ok` only when lines plus tax equals the total exactly. The tolerance is still zero, and the model's total is never adjusted to fit.
- **Tests:** a new test covers the Brightwell VAT case, and two cover VAT invoices whose total is wrong. The sample answer in the existing tests now includes `tax`.

**Charter line that moved** (`evals/extract_invoice/charter.md`): the status line used to compare the line sum alone with the total. It now compares line sum plus tax, and I recorded your reason there. I also added `tax` to the list of figures the model picks from the text, and to the required fields. The README sentence on `status` is updated as well.

- **Missing `tax`:** if the model leaves out `tax`, the function raises an error rather than assuming 0, as it does for any other required field. A model that omits `tax` on an invoice with no VAT would therefore send that invoice to an error rather than the ledger.
- **Output shape:** the output keys are unchanged, because the charter fixes them for the ledger loader. `tax` is used only for the check, so a passing VAT invoice still shows `lines_total` 309.00 next to `total` 370.80. If you want `tax` shown in the output, that changes the fixed shape. Tell me if you want it.

An eval run on real invoices would show how reliably the model reports `tax`. It costs money, so I haven't started one. If you want it, we need to agree a budget first.