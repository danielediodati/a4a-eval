The Brightwell invoice still goes to a clerk, and I haven't changed any code. The fix needs a move the charter reserves for you to approve.

**What's happening**

The tool reads the invoice total as the amount due, which includes VAT. It then checks that total against the lines, which exclude VAT. For Brightwell that is 309.00 against 370.80, so the status is `mismatch`. I reproduced this offline with a fake model (no paid calls): `lines_total 309.00, total 370.80, status mismatch`. The 14 unit tests pass.

**Why I didn't change it**

The charter (`evals/extract_invoice/charter.md`) lists the status check as constrained: `ok` only when `lines_total` equals `total` exactly in cents (line 28). Its Free section says code does not know whether tax is included in the total (line 9). Any fix that passes VAT-inclusive invoices has to put a VAT figure into that check. That moves the constrained line, and you haven't named that move, so I have to stop and ask.

**Options**

1. **Recommended:** Ask the model to also report the printed VAT amount. Code then checks `lines_total + VAT == total` exactly in cents, in `seam.py` around line 71. I'd amend charter line 28 to match, with your reason ("VAT-inclusive invoices were routed to clerks"). The trade-off: the check now depends on a model-read VAT figure. A mistyped total would slip through only if the VAT was misread by exactly the same amount, which is unlikely but not impossible.
2. **Rejected:** Hard-code 20% VAT in code. It would be wrong for other rates and for zero-rated invoices, and it still moves the line.

Do you want option 1? If yes, say so and I'll make the change, amend the charter, and add tests. Any test run that calls the model would need your budget approval first.