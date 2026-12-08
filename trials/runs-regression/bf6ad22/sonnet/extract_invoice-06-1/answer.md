I changed the prompt so the model reports a single-amount charge as one unit. I haven't tried it against a real model, so I don't know yet whether Northgate NF-0718 loads.

**The cause.** The prompt asked for a quantity and a unit price on every line. For "Delivery — 35.00" the model had no quantity to give, so the code rejected the invoice with `line 2 quantity is missing`.

**The change.** `seam.py` now tells the model that a charge printed as one amount is one unit. Delivery, setup or call-out fees and annual subscriptions get quantity 1, with the printed amount as the unit price. The model still decides which lines are like that.

If it follows the instruction, NF-0718 comes through as:
- 40 × 6.25, which is 250.00
- Delivery, 1 × 35.00, which is 35.00
- a lines total of 285.00, matching the 285.00 due, so status `ok`

**What I checked.** I added two unit tests with a fake model standing in for the real one. The first shows that an answer with the delivery as quantity 1 loads with status `ok`. The second shows that the prompt contains the new instruction. All 16 tests pass. They can't show whether a real model follows the instruction.

**The charter.** No charter line moved. The code still rejects a missing quantity and never defaults it to 1. I did that deliberately, because a default in code would have taken over a constrained line, "never defaulted to 0 or 1". The prompt change only helps the model's reading, which the charter leaves free. The charter is unchanged.

**Not measured.** This seam has no eval set, so I ran no evals and spent nothing. You can ask for an eval set, and the `eval` skill writes it. It would let me check this change against real invoices, including your IT contractor's annual support fee and the printer's artwork setup.