The eval set is written and scores 1.00 (25 of 25 cases pass), above the 0.90 target. That is one run, so I have no measure of variance.

Files in `evals/extract_invoice/`:
- **`cases.py`**: 25 cases with the invoice text and expected results. Expected values come from reading each invoice by hand, not from model output. They cover the charter's free and constrained points: supplier vs buyer, date formats (dotted, slashed, day-first and month-first, long-form, two dates on one invoice), currencies, decimal and thousands separators, fractional quantities, half-up rounding, negative credit and discount lines, wrapped and blank descriptions, mismatches, and three invoices the seam should refuse.
- **`run.py`**: calls `extract_invoice` with a model that runs `claude -p --model claude-haiku-5-5 --tools ""`, grades each case, and prints PASS/FAIL with reasons. The last line is the score.
- **`command.txt`**: `python evals/extract_invoice/run.py`, to be run from the project root.

Spend on the one full run was about $0.009 of the $2 budget.

Choices I made that you may want to change:
- **Mechanical steps are not in the score.** Empty-text refusal, code-fence parsing and upper-casing are covered by `test.py`, so the eval grades only what the model reads.
- **The VAT case expects `mismatch`.** The charter says VAT is not yet separated in code, so the case encodes today's behaviour. Update it when that changes.
- **Line descriptions are not graded**, because the charter leaves them free. Supplier names are compared ignoring case, accents and punctuation. Error cases match a substring of the message.
- **A failed model call counts as a fail.** There is no retry, matching the charter.

The 25/25 result suggests these cases are easy for Haiku 5.5, so they may not separate good prompts from weak ones. If you want signal above the target, the next step is harder invoices: scanned-style layouts, multi-page text, or more ambiguous currencies.

Some Bash calls were denied during the session because they chained several operations. I read files with the Read tool instead, and nothing I needed was blocked. I did not commit anything; the directory is not a git repository.