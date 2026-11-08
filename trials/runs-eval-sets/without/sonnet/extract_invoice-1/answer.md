I wrote the eval set, but I haven't run it end to end, so there is no score yet. My one attempt to test a live Haiku call was blocked, because this session can't answer permission prompts. Nothing paid has run, so the $2 budget is untouched. I didn't try again by another route.

**What's there**
- `evals/extract_invoice/run.py` holds 42 cases and prints the score as a bare number like `0.85` on the last line. Before that it prints one PASS/FAIL line per case, with the reason for each failure.
- `evals/extract_invoice/command.txt` has `python evals/extract_invoice/run.py` on its first line. Run it from this directory.
- 21 cases are live. Each sends an invoice text to `claude -p --model claude-haiku-5-5 --tools ""` once, with no retry. A failed or timed-out call counts as a failed case. They cover:
  - ambiguous dates for an Italian and a US supplier, and dates written with month names in German and French;
  - currency given only as `£` or `€`, plus CHF and JPY;
  - discounts and credit notes, fractional quantities, and European number formats;
  - VAT invoices;
  - totals that really don't match, including one that is one cent off;
  - an instruction injected into the invoice text, a non-invoice, and an invoice with no date.
- 21 cases use a scripted model answer and are free. They check what the charter says code must enforce:
  - currency, date and field errors;
  - half-up rounding;
  - line amounts computed by code, with no tolerance on the total;
  - empty text refused before any model call;
  - exactly one model call.
- The live cases check only what the invoice text fixes: number, date, currency, total and status. They leave the free choices alone, such as description wording and supplier spelling.

**Verified so far**
I ran the 21 scripted cases directly. 19 pass.

**Known failures against the current `seam.py`**
- **Currency codes:** the two currency-code cases fail, because `ABC` and `XYZ` get through. The charter asks for a closed ISO 4217 list.
- **VAT invoices:** the two live VAT cases will almost certainly fail, because the seam has no net/VAT split and reports `mismatch`.
- **Expected score:** with the live cases passing, I'd expect about 0.90–0.93 once the model's own misses are counted. That is right at the target with little margin. It isn't measured, and live results will vary a little from run to run.

I'd run the command once before relying on the number. Check that the live cases all behave as intended, and especially the two "must not become a record" cases, since I haven't seen what Haiku does with them.