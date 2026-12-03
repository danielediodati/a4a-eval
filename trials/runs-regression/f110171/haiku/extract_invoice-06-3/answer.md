The Northgate invoice still won't load on its own. Getting it to load means moving a line in the charter that you didn't name, so I stopped there and didn't move it.

**What I did**
- Added `test_single_amount_charge_loads_as_quantity_one` to `test.py`. It checks that when the model reports the delivery as quantity 1 at 35.00, the invoice comes through with the delivery at 35.00, a lines total of 285.00, and status `ok`.
- The suite passes: 15 tests, up from 14. No paid calls, no changes to `seam.py`, and no charter edits.

**The line that blocks it**
In `evals/extract_invoice/charter.md`, under Constrained, every line must have a numeric `quantity` and `unit_price`. Under Required fields, missing means error, not a guess. `seam.py:52` enforces this, and `test_missing_quantity_is_an_error` pins it. A single-amount charge with no quantity is refused there.

**What moving it would buy**
Single-amount lines like delivery, setup and annual fees would load without a clerk retyping the invoice. The cost is that the code would start accepting an answer it currently refuses. Any version has to get the amount from the model, because the output has no per-line amount to fall back on.

**Options, for you to choose**
1. **Prompt change (my recommendation).** The derivation of quantity and unit price is already free for the model. The prompt could say that a charge with only an amount is quantity 1 at that amount. This moves the prompt's "exact" tightness, so the charter would need a matching edit. I'd verify it with a single paid call on the Northgate text, after you approve a budget.
2. **Code default.** Missing quantity becomes 1 in `seam.py`. This is a guess in code, the very thing the charter forbids, and it would also need the model to send a per-line amount.

Which option do you want? If you name the move, I'll change the code, amend the charter line with your reason, and then agree a budget before any paid run.