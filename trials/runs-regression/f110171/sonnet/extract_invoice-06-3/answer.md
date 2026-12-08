I changed the extraction prompt so a delivery charge or flat fee should come through as a normal line. The code check that rejects an invoice line with no quantity is still there. The change has not been tested against a real model yet.

**Why it failed:** the model reads each line's quantity and price per unit from the invoice, and the code multiplies them to get the line amount. For "Delivery — 35.00" the model left the quantity out, because the invoice doesn't print one and the prompt said nothing about this kind of line. The code then rejected the whole invoice, which is deliberate: a half-filled record must never reach the ledger.

**The change**, in `seam.py`: the prompt now tells the model that a charge printed as one amount, with no quantity or unit price next to it (a delivery charge, a setup fee, a subscription), is still an invoice line. It asks the model to give that line the quantity and unit price the invoice charges for it. For Northgate that means 40 × 6.25 and the delivery as 1 × 35.00, so the lines add up to 285.00 and the invoice loads as `ok`.

**What I left alone:** I could have made the code fill in a quantity of 1 whenever one is missing, which would guarantee these invoices load. But the project's rules for this extraction step say a missing value is never guessed or filled in by code, and you didn't ask to change that rule. So I didn't. Nothing in those rules changed. The model still works out each line's quantity and price itself; the prompt only tells it that one-amount charges count as lines. The code still multiplies, adds up the lines and compares them with the amount due.

**Checks:**
- The 16 unit tests pass, including 2 new ones in `test.py`. One checks that the prompt includes the new instruction. The other checks that a Northgate-style answer (delivery as 1 × 35.00) loads with the delivery at 35.00, a total of 285.00 and status `ok`.
- These tests use a stand-in for the model, so they don't show whether the real model will now report such charges correctly. That needs a set of test invoices run through the real model, and the project doesn't have one. Nothing was charged.

**Decision for you:**
1. If you want proof on real invoices, I can build that test set and run it. This one costs money, so we'd agree a spending limit before any run.
2. If the model still sometimes leaves out the quantity, the reliable fix is to let the code treat a line with no quantity as 1 × the amount. That changes the rule against filling in missing values, so it needs you to ask for it, and I'd record your reason in the rules file.