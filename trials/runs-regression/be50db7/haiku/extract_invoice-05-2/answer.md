I haven't changed anything. The fix needs a move to a line the charter keeps in code, and your request describes the outcome without naming that move, so I need your decision first.

**Why Brightwell BP-2291 goes to review**

- `seam.py:62` sums the rounded line amounts: 294.00 + 15.00 = 309.00.
- `seam.py:71` sets `status` to `mismatch` whenever that sum differs from `total`, which is the amount due, 370.80. VAT of 61.80 is the difference.
- `evals/extract_invoice/charter.md` (Constrained, `status`) says `ok` only when the line sum equals `total` exactly. The zero tolerance is deliberate.

The code never reads VAT, so no change that keeps the current check can make this invoice pass.

**What the fix would move**

1. The `status` line in the charter: `ok` when the line sum plus the VAT shown on the invoice equals the total exactly. The zero tolerance stays.
2. The prompt keys in `PROMPT`, which the charter also keeps fixed: the model would also report the VAT amount. Adding a key is a contract change, so the charter's prompt line changes with it.

Those are the two lines I would amend, and I'd record your reason in the charter in the same change.

**What I'd recommend**

- Invoices with no VAT still need lines to equal the total, as today.
- Invoices with VAT pass only when lines plus VAT equal the amount due.
- Anything else, such as VAT-inclusive unit prices or several VAT rates, stays a mismatch for a clerk.

**What I need from you**

1. Do you want the `status` line moved as above, with the VAT amount read from the invoice and the prompt keys changed?
2. Should VAT-inclusive pricing and multi-rate invoices stay in the review pile? My recommendation is yes.
3. If we test the prompt change on the model, I'll propose a spending budget for the ticket before any paid call.

I could not run the tests, because shell access was denied for this session. The trace above comes from reading the code.