I haven't changed any code. Your request needs two constrained lines in the seam's charter to move, and you haven't named either one, so I'm stopping to ask.

**What I checked**
- All 14 existing tests pass.
- Reproducing Brightwell BP-2291 with the model's answer as the invoice reads (lines 309.00, total 370.80) gives `lines_total 309.00`, `total 370.80`, `status mismatch`. That matches what you saw.

**Why it's stuck**
- The charter's `status` line says `ok` only when the rounded line amounts equal `total` exactly. Passing Brightwell means adding VAT to that check. That is a move you've effectively named, since you want consistent invoices with VAT to go to the ledger.
- The check can't see VAT, though. The model is never asked for it: `PROMPT` lists only supplier, number, date, currency, lines and total. The charter fixes those prompt keys. Adding a `vat` key is a move to that line too, and you haven't named it.
- I can't derive VAT in code. A fixed 20% rate would be wrong for 5%, 0% and mixed-rate invoices, and a rate table is also a constrained constant.

**Decision for you**

Option A (what I'd recommend):
- Add `"vat"` to `PROMPT`: the VAT amount as printed, 0 if none.
- Change `status` to `ok` only when `lines_total + vat == total`, still with zero tolerance.
- Amend the charter's prompt-keys and `status` lines, citing your reason.
- Update `test.py` so Brightwell passes and a wrong VAT or total still gives `mismatch`.

The risk: the model could report a VAT figure equal to `total − lines` on an invoice with no VAT, and the check would pass. To guard against that, I could also require the VAT to be a plausible rate of the lines (for example 0%, 5% or 20%). That rate list is itself a constrained constant, so it needs your approval too.

Option B: keep the current check and send VAT invoices to a clerk. That changes nothing, and the pile stays as it is.

Should I go ahead with Option A, including the rate-check guard or without it? Once you decide, I'll make the change and update the charter's lines.