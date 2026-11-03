I haven't changed anything yet, because the fix needs a constrained line moved and you haven't asked for that move.

**The line in the way:** `evals/extract_invoice/charter.md` lists "quantity and unit_price: must be present" under Constrained. `seam.py:52` enforces it, so a row like "Delivery — 35.00" is refused with `line 2 quantity is missing`. Nothing else in the code blocks it.

**Two ways to load these invoices, both of which move that line:**

- **A. Code defaults a missing quantity to 1.** This is the smallest change, about three lines in `seam.py`. The drawback is that any product row where the model drops the quantity would also be silently set to 1. Those would usually end as `mismatch` and go to a clerk, but the record would carry a quantity the invoice never printed.
- **B. The prompt tells the model to report a single-amount charge as quantity 1, unit_price = the amount.** The code still refuses a missing quantity, so a dropped product quantity is still caught. The change is one sentence in `PROMPT`. The drawback is that it is a prompt rule, so it needs a paid check to confirm the model follows it.

I recommend B. Under AGENTS.md, a move like this has to be named in your request before I make it, which is why I'm stopping here. If you approve B, I'll make the prompt change, amend the charter's quantity line and its prompt-wording line with the reason, and add a unit test for a flat charge.

**What I haven't checked:** I don't know what the model currently returns for the Northgate invoice. It may leave `quantity` out or send `null`. A live check on that invoice would be a paid call, so I'd need your approval and a spending budget for this ticket before running it.

**Baseline:** `python -m unittest` passes all 14 tests. I made no model calls.

Which do you want: A, B, or something else?