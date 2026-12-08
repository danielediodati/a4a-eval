An invoice with a single-amount charge like the delivery line now loads. The Northgate example comes through as two lines, with delivery at 35.00 and a total of 285.00 that matches the lines (`status: ok`). All 18 unit tests pass, up from 14.

**What changed**

- **`seam.py`**: a line with no quantity (absent, null, or blank) is now read as a single charge with quantity 1. Its `unit_price` is the printed amount, so the amount is 35.00. A quantity that is present but not a number is still refused, and a missing `unit_price` is still refused.
- **`evals/extract_invoice/charter.md`**: the line "quantity must be present" moved. It is now "absent means a single charge, quantity 1; present means it must be a finite number." The charter records the reason you gave. `unit_price` keeps its "must be present" line.
- **`test.py`**: I replaced the test that expected "quantity is missing" with tests for the single-charge case, the Northgate invoice, and the cases that are still refused.
- **`README.md`**: one sentence on how single-amount lines are read.

No new seam was created, since no new model call was added. I did not change the prompt, so the model is asked the same question as before.

**What I did not verify**

- The tests use a fake model. I did not make any paid model calls, so I have not checked whether the live model puts "Delivery — 35.00" into `unit_price` with `quantity` empty. If it writes the amount into `quantity` instead, the line would still be refused. A small live run on the Northgate invoice would settle this, but it needs your approval and a spending budget first.
- The repo has no eval set for this seam, so there was no eval to measure the change against.