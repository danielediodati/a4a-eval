I changed the prompt in `seam.py` so the model should now return amounts like "1.250,00" as 1250.00. I haven't tested that against a real model, so I don't know yet whether it fixes the Kessler and Cartiera Lombarda invoices.

**Cause:** the prompt never told the model how to write amounts. The charter says the prompt asks the model to turn "1.234,50" into a number, but it didn't. The model copied "1.250,00" straight from the page, and the code correctly refused it.

**Change:** the prompt now tells the model to write each amount as a plain number with no thousands separators or currency symbol. It also tells the model to read each amount in the style the invoice uses. It gives the German/Italian "1.250,00" and British "1,250.00" forms as examples, both meaning 1250.00.

**Charter:** no line moved and I didn't edit the charter. I deliberately did not teach the code to parse "1.250,00" itself. That would loosen the "must parse as Decimal" check, and "1.250" is ambiguous without the invoice's context.

**Tests:** all 16 tests pass. I added one checking the prompt carries the instruction. I added another confirming code still refuses a raw "1.250,00" (it fails with `total is not a number: '1.250,00'`).

**Eval:** `evals/extract_invoice/` has a charter but no eval set. Checking this on real invoices means paid model calls, which I won't start without your approval. If you want that, I'd first agree a spending budget with you for the whole ticket. A small set would cover German, Italian and British invoices, including large totals, and I'd run it on the cheapest model first. Do you want me to set that up?