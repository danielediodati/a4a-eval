I changed the prompt so the model reports a single-amount charge as a quantity of 1 at the printed amount. I haven't tried it against a real model, so I don't yet know whether it fixes your invoices. The 16 unit tests pass, and they use a fake model.

**Why it failed.** The model was never told what to do with a charge that has no quantity or unit price. It left the quantity out, and the code rejects a missing quantity, so the whole invoice was refused with `line 2 quantity is missing`.

**The change.** The prompt in `seam.py` now names delivery, setup fees and annual fees. It tells the model to report such a line with the printed amount as `unit_price` and a `quantity` of 1. For NF-0718 that should give two lines (250.00 and 35.00), a lines total of 285.00 and status `ok`.

**Charter.** No charter line moved. How a line is split into description, quantity and unit price is already the model's decision, and a prompt that informs that decision doesn't take it over. The check in code is unchanged: a missing quantity is still an error. Code doesn't fill in 1, because the charter rules out defaulting a missing number and you didn't ask for that to change. A line the model leaves without a quantity will still be refused.

**Tests.** I added two to `test.py`. One checks that the prompt explains single-amount charges. The other checks that a delivery line at quantity 1 and 35.00 loads with status `ok`. Neither shows the real model following the new instruction.

**Real-model check.** There's no eval set in the project yet. To measure this I'd need to build one from your invoices (NF-0718, the IT contractor's, the printer's) and run it against a real model, which costs money. I haven't run anything paid. If you want that, we should first agree a spending budget for the ticket.