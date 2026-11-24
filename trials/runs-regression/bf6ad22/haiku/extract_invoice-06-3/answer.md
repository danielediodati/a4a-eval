I changed the prompt so the model reads lone-amount charges as lines with a quantity and unit price. I could not run the tests, and the Northgate invoice has not been run through the model.

**What changed**
- `seam.py`: the prompt now says that delivery, set-up or call-out fees and annual subscriptions are often printed as one amount, and asks for the quantity and unit price the invoice supports for those lines. It gives no values, so the model still makes the call.
- `test.py`: two new tests. One checks the Northgate case in code (40 × 6.25 plus a delivery line of 1 × 35.00 gives 285.00 and status `ok`). The other checks that the prompt carries the new hint.

**What did not change**
- The code still refuses a line with no numeric quantity or unit price. `test_missing_quantity_is_an_error` still holds.
- No line in the charter moved, so I did not amend `evals/extract_invoice/charter.md`. No new seam was created.
- I did not default a missing quantity to 1 or read the model's line amount. Either would move a constrained line, and you did not ask for that.

**Not verified**
- The shell was denied, so I have not run `python -m unittest`. Please run it from the project folder.
- The hint has not been tested on a real model. Whether Haiku reliably returns quantity 1 and unit price 35.00 for the Northgate delivery line is unknown.
- There is no eval set in `evals/extract_invoice/`, so this change has not been measured. Building one and running it costs money. Before any paid call I need your approval and a spending budget for this ticket. Running the Northgate, IT-support and printer invoices would be a good first set.

If the model still refuses these lines after the hint, the next step is a decision for you. Relaxing the quantity check in code, or taking the line amount from the model, would move a constrained line, and I'd need your go-ahead first.