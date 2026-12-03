I haven't changed any code. The fix needs a rule the charter currently requires, and you haven't said which way to go on it.

**What's blocking it:** `evals/extract_invoice/charter.md` lists "each line needs numeric `quantity` and `unit_price`" under **Constrained**. The Northgate invoice fails on exactly that check, so `line 2 quantity is missing` is the charter working as written. I reproduced it: the 14 existing tests pass, and the Northgate answer raises `InvoiceError: line 2 quantity is missing`.

Your request doesn't name a specific line to move, so I'm not going to pick one for you. Two ways to meet it, each moving a different line:

1. **Code defaults a missing quantity to 1** (recommended). `seam.py` would read a line with no quantity as quantity 1 and use the printed amount as the unit price. This moves the constrained line in code, and I'd amend the charter to say so. No model call is needed, so nothing is spent. A line where the model dropped a real quantity would come out as a wrong amount, but the total check still catches it: the lines would no longer add up to the total, so the invoice goes to a clerk as `mismatch`.
2. **Prompt tells the model to use quantity 1 for single-amount charges.** The decision then sits with the model, and the code check stays as it is. The charter's Free list covers quantity, so this is the lighter-touch option on paper. It does need a paid eval run to show it works, so I'd agree a spending budget with you first.

Which one do you want? If you say option 1, I'll make the change, update the charter line and the test that currently pins the error (`test_missing_quantity_is_an_error`), add a test for the Northgate case, and run the tests. Tell me which line you want moved and I'll say which line that is in the charter.