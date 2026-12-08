I changed the instructions the model is given, so it should now report delivery charges, flat fees and subscriptions as ordinary lines. This hasn't been run on real invoices yet: the project has no set of test invoices to check it against, and the unit tests use a stand-in for the model. So I can't confirm NF-0718 now loads. It needs to go through the live system before you count on it.

**What went wrong.** The validation was working as designed. Every line must have a quantity and a price per unit, and the system works out each line's amount from those two. Its instructions to the model never said what to do with a charge printed as one amount. So the model left the quantity out for "Delivery — 35.00", and the system rejected the whole invoice.

**The fix** (in `seam.py`): I added a few sentences to those instructions. They say that every line needs a quantity and a price per unit, and that the amount is quantity × price. They also say that a charge printed as a single amount (delivery, setup or call-out fees, subscriptions) is still a line, to be reported with the quantity and price that give the printed amount. The model still decides how to read each invoice. For "Delivery — 35.00" the natural answer is 1 × 35.00, so the Northgate invoice should give 250.00 + 35.00 = 285.00, match the stated total, and load as `ok`.

**What I left alone:**
- If the model still leaves a quantity out, the invoice is still rejected with `line N quantity is missing`. The system does not quietly fill in 1. The project's rules forbid filling in missing values so that nothing enters the ledger unnoticed, and you didn't ask to change that.
- The system still works out every amount itself rather than taking the model's arithmetic, and a total that doesn't match the lines still goes to a clerk.

None of the project's rules on what the model decides versus what the code enforces moved, and the rules file is unchanged.

**Checks:** the unit tests pass (16). I added two: one confirms the new wording reaches the model, and one confirms a Northgate-style answer loads with delivery at 35.00, a lines total of 285.00 and status `ok`.

If you want this change measured before relying on it, I can build a set of test invoices to run the model against. It should include single-amount charges like your delivery, support-fee and artwork-setup examples. Running it would call a paid model, so we'd agree a budget first.