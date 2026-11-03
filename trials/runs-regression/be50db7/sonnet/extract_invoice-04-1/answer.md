I changed the prompt so the model writes amounts as plain decimals. I haven't run it against a real model, so I can't say yet that the Kessler invoice now comes through as 1250.00. The unit tests pass (16), but they use a fake model.

**Cause:** the model was copying "1.250,00" straight into the JSON, and the code correctly refused it as not a number. Reading the number style of the supplier's country is the model's job. The prompt never told it to normalise, so I fixed it there.

**Change (`seam.py`):** the prompt now says invoices use their country's number style ("1.250,00", "1 250,00" and "1,250.00" all mean 1250.00). It asks for `quantity`, `unit_price` and `total` as plain decimals: digits, a point for decimals, no thousands separators and no currency symbol.

**Tests (`test.py`):** I added two. One checks that the prompt carries the instruction. The other checks that a raw "1.250,00" reaching the code is still refused.

**Charter:** no line moved and I left the charter untouched. Code still decides what counts as a valid number, and the model still decides how to read the invoice. I didn't add a separator-guessing parser in code. That would loosen the number check, and a value like "1.250" can't be told apart from 1.25 without knowing the locale. That decision is yours if you want it.

**Not measured:** `extract_invoice` has no eval set, so the change is unmeasured. Nothing paid has run. To check it on real invoices, I'd need you to ask for an eval set with some German and Italian cases and set a target. We'd also agree a spending budget first.