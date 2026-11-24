I haven't changed any code yet, because the fix needs a constrained line to move and you haven't asked for that move in so many words.

**What's wrong:** `status` is `ok` only when the sum of the line amounts equals `total` to the cent (`seam.py:71`). The charter lists this as constrained. The model's `total` is the amount due, which includes VAT, so every invoice with VAT fails the check. Brightwell reproduces this offline: lines 309.00, total 370.80, status `mismatch`. The 14 existing unit tests pass.

**What fixing it needs:** the code can't see the VAT figure, because the output has no field for it. Getting Brightwell through without anyone touching it takes three changes:

1. **Extraction (free):** the model also reports the VAT amount, and the subtotal if the invoice shows one. Adding these fields changes the prompt template and the answer format, which the charter also lists as constrained.
2. **Status check (constrained, moves):** `ok` when the line sum equals the subtotal and subtotal plus VAT equals `total`. Code checks the figures against each other. It does not apply a fixed 20% rate, because rates vary and a hard-coded rate would be a constant taking over a decision.
3. **Charter:** amend the output, prompt and status lines in `evals/extract_invoice/charter.md` with your reason.

**What stays as it is:** a wrong quantity or a mistyped total is still a mismatch when the figures don't reconcile. The new check is only as good as the model's reading of the VAT line. If the model misreads VAT, an invoice could pass that should go to a clerk. Checking that on real invoices needs a paid eval run, which I won't start without a spending budget you agree.

Should I make the change along those lines, moving the status line and amending the charter? If you'd prefer a different shape, such as a VAT check that takes a tolerance, say so before I start.