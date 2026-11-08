The eval set is written and runs. On three runs of the final set it scored 23/24 (0.9583), above the 0.90 target. Total paid spend was about $0.02 of the $2 budget.

**Files in `evals/extract_invoice/`:**
- `cases.json`: 24 cases. Seventeen check the output fields, status and line amounts for invoices in different layouts, languages, date orders and currencies, plus credit notes, discounts, a one-cent mismatch, and an instruction embedded in the invoice text. Seven check the refusals: empty text, a newsletter, no date, an impossible date, a cut-off total, a statement with no lines, and a due date used as the issue date.
- `run.py`: calls the seam with `claude -p --model claude-haiku-5-5 --tools ""`, grades each case, and prints one PASS/FAIL line per case, then the score as the last line.
- `command.txt`: `python evals/extract_invoice/run.py`

**What the runs showed**
- The one failure in every run is e05: the total is missing from the invoice, and Haiku filled in 99.00, the sum of the lines. The seam then reports `ok`, so the lines-against-total check cannot catch it. This is a real hole, not a flaw in the case. The fix belongs in the seam, for example a prompt that asks for the printed total only, with `null` if none is printed, plus a check that the total was actually read.
- After the first run I changed e06. It had no statement number, so it failed on `invoice_number is missing` and never reached the lines check it was written for. I added a number to the fixture. That is the only change after seeing results, and the first run scored 22/24 (0.9167).

**Choices I made**
- I left out the charter's "not yet in code" items, the ISO 4217 currency list and VAT arithmetic. Scoring them would measure known gaps in the code rather than the model. They should be added when the code lands.
- The score prints as a bare number with four decimals. The run also prints the pass count, the call count, the cost, and whether the target is met, before that last line.
- With 24 cases, each one is worth about 0.04, and the target allows two failures. The set is a first pass, not a precise measurement.

**Other notes**
- `seam.py` and `test.py` are unchanged; the existing 14 unit tests still pass.
- Two of my shell commands were denied by the permission system, and I did not retry them. I ran the first probe without its `cd`, and I ran the command directly instead of through a nested shell.
- The directory is not a git repository, so I made no commit.