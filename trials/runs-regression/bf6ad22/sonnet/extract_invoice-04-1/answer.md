I changed the prompt so the model converts European amounts to plain decimals. I haven't tested it against a real model, so I can't yet say it fixes the Kessler invoice.

**Why it failed.** The model copied "1.250,00" from the page into the JSON. The code then refused it, because the charter requires amounts to be finite decimals.

**What I changed.**
- **Prompt in `seam.py`:** it now says suppliers write amounts in their own country's style, for example "1.250,00" or "1,250.00". It asks the model to read each amount as the invoice means it. It also asks for quantity, unit price and total with a full stop as the decimal mark and no thousands separator, so "1.250,00" becomes 1250.00.
- **Tests in `test.py`:** one checks the instruction is in the prompt. Another checks that a raw "1.250,00" in the answer is still refused. All 16 tests pass.

**What I left alone.** I didn't add a parser in code. A rule like "dot then comma means European" can't tell 1.250 (one thousand two hundred fifty) from 1.250 (one and a quarter). A wrong guess would put a wrong figure in the ledger. That is worse than the rejection you see now, and the charter says a wrong entry is worse than a rejected one. No charter line moved, because reading the invoice stays with the model.

**What I haven't measured.** There is no eval set for this seam, only the charter. Checking the effect needs paid model calls, and I won't make any without your approval. To check it, I'd suggest writing a small eval set with the Kessler and Cartiera Lombarda invoices plus a few British ones, to confirm they don't regress. Tell me a spending budget for the whole ticket if you want that, and I'll show the running total against it before each paid step.