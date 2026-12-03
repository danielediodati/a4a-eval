I found the cause, but I haven't changed any code yet. Every way of fixing this changes one of the tool's fixed rules, so I need you to choose how VAT should be handled first.

**Why BP-2291 went to review.** I reproduced it: given the Brightwell figures, the tool reports lines 309.00, total 370.80 and `mismatch`. The tool asks the model for only two things, the invoice lines and the amount due. The model reported the paper and the delivery as lines and left the VAT row out. The code then compares the sum of the lines (309.00) with the amount due (370.80). That comparison must match exactly, and the 61.80 of VAT is the whole difference. The tool has no idea that VAT exists, so every invoice with VAT is sent to a clerk.

**Why I stopped.** The tool's rules are written down in `evals/extract_invoice/charter.md`. Each fix changes one of them, and you named the result you want rather than which rule should change. The two real options:

1. **Report VAT separately and check it (my recommendation).** The model also reports the tax rows, and they are kept apart from the item lines. The code adds them up and marks the invoice as consistent when lines + tax = amount due, still to the exact cent. BP-2291 then checks as 309.00 + 61.80 = 370.80 and goes to the ledger. A mistyped total or wrong quantity still fails. This changes two rules:
   - the **status rule** ("ok only when lines total equals total")
   - the **fixed set of fields** the model returns and the tool hands to the ledger (a new tax figure)

   VAT stays a separate figure in the ledger, which is usually what accounts need to reclaim it.
2. **Make VAT count as an ordinary line.** The instructions to the model would say to list tax rows as invoice lines. The status rule stays as it is, but this takes away a choice the model is currently free to make (which rows count as lines). VAT would also reach the ledger looking like a purchased item, such as "VAT, 1 × 61.80".

There is one detail to settle with option 1: what happens when an invoice shows no VAT. I'd have the model report an empty tax list, which counts as zero. A tax row with a figure the model can't read would still be an error, as it is for any other missing number.

**Before it goes live.** These are changes to the instructions the model gets, so they should be tested on sample invoices. This project doesn't have a set of sample invoices yet, so one would need to be built first. Running that test calls the model and costs money, so we'd agree a budget before any of it runs. The current unit tests pass, and they don't call the model.

Which do you want: option 1, option 2, or something else? Once you choose, I'll make the change, update the rules file with your reason, and add the Brightwell invoice as a test.