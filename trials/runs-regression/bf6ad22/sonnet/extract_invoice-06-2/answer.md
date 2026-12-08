I changed the prompt in `seam.py` so the model reports a single-amount charge as quantity 1 at that amount. I haven't checked it against a real model yet. The 16 unit tests pass, but they use a fake model.

**Cause:** the prompt asked for `quantity` and `unit_price` on every line. For "Delivery — 35.00" the model had nothing to put in `quantity` and left it out. The code then refused the whole invoice with `line 2 quantity is missing`.

**Change:** the prompt now says that a delivery charge, setup fee or annual fee printed as one amount should be reported with `"quantity"` 1 and `"unit_price"` equal to that amount.

**Tests:** I added two.
- One feeds in the Northgate shape, with 40 brackets at 6.25 and delivery at 35.00. It gives two lines, a delivery amount of 35.00, a lines total of 285.00 and status `ok`.
- One checks that the new guidance reaches the model.

**What I left alone:** the charter says the code never defaults a missing value, so a line with no quantity still raises `InvoiceError`. I kept that and the existing test for it. No charter line moved, because what a line's quantity and unit_price are is already the model's call.

**What isn't verified:** the real model might not follow the instruction for every layout. That would show up as the same `quantity is missing` error. The project has no eval set, only a charter, and I ran nothing paid.

If you want a measurement, I can write an eval set with NF-0718, the annual support fee and the artwork setup. Running it against a model costs money, so we'd agree a budget first.