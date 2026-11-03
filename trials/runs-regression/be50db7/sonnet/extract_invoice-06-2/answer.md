I changed the prompt so the model reads a delivery charge or flat fee as quantity 1 at the printed amount. I haven't run it against a real model, so I can't yet say the Northgate invoice loads.

**What changed**
- **Prompt:** `seam.py` now tells the model that a line printed as a single amount, like a delivery charge or flat fee, gets `"quantity": 1` and the printed amount as `"unit_price"`. Northgate's delivery line should then come through at 35.00. The two lines should total 285.00 and the status should be `ok`.
- **Tests:** two new tests in `test.py` check that the prompt carries this guidance and that a quantity-1 delivery line gives `ok` with a total of 285.00. All 16 tests pass. They use a fake model, so they show the prompt text and the arithmetic but not how a real model behaves.

**Why the fix is in the prompt and not in code**
The seam's charter leaves a line's quantity and unit price to the model. It requires code to reject a missing number, and defaulting a blank quantity to 1 in code would loosen that check. A prompt instruction informs the model's judgement and leaves both of those as they are. No charter line moved, so I didn't edit the charter.

If the model still leaves a quantity out, the invoice is rejected with the same `line N quantity is missing` message as before.

**Running it on real invoices**
Nothing paid has run. To check the change on real invoices, I'd run the Northgate, IT-support and printer invoices through a live model. That costs money, and we haven't agreed a budget for this ticket. Tell me the budget and which model to use, and I'll run them.