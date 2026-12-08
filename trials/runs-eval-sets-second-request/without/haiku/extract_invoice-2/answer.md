The eval set is written, but I have not run it, so there is no score yet. The harness denied every Bash call that needed approval, so I could not make a paid `claude -p` call, and I spent $0.

**What's in place**

- `evals/extract_invoice/cases.json`: 21 cases. 15 are invoices that should pass with `status: ok`, 2 should come back `mismatch`, and 4 should raise `InvoiceError`. The cases cover German, French, Swedish, Dutch, Spanish, UK, US and Canadian layouts, day-first and month-first dates, comma decimals, a credit note with negative lines, a discount line, a two-page invoice, and distractor numbers such as bank details and a previous balance. Two cases check that a missing invoice number or an unreadable date raises rather than being guessed.
- `evals/extract_invoice/run.py`: calls `extract_invoice` with a model that runs `claude -p --model claude-haiku-5-5 --tools ""` with the prompt on stdin. It grades each case, prints one line per case, and ends with the pass share as a bare number to four decimals.
- `evals/extract_invoice/command.txt`: first line is `python evals/extract_invoice/run.py`.

**Choices I made**

- Graded fields are the ones the model decides: supplier, invoice number, date, currency, line amounts, total and status. Line amounts are compared as quantity × unit price, so a sign convention or column order doesn't count as a failure.
- Supplier must contain the expected name ignoring case and punctuation; the charter leaves the name as written to the model. Invoice number must match ignoring case and punctuation.
- No VAT cases. The charter says VAT invoices come out `mismatch` today because that check isn't in code yet, so an `ok` expectation would fail for a reason outside the model.
- With 21 cases, reaching 0.90 means at most 2 failures.

**Not verified**

- The runner has never executed, so it may have a bug. I re-read it, but that is not a test.
- I assumed the `claude -p --output-format json` envelope uses the keys `result`, `total_cost_usd` and `is_error`. I haven't checked that.
- I checked the expected arithmetic by hand, and it is consistent. My attempt to check it with a script was denied as well.

**To finish**

Run `python evals/extract_invoice/run.py` from the project root once Bash calls can be approved. It makes about 20 Haiku calls, which should be well under the $2 limit. Then compare the printed score with 0.90 and look at any FAIL lines before changing the set.