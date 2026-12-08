The eval set is written and the command prints the score as its last line. The score is 0.9655 (28 of 29 cases pass), above the 0.90 target. It was 28 of 29 on two separate runs.

**Files** (in `evals/extract_invoice/`):
- `cases.jsonl`: 29 cases. 24 invoices with expected records, including two mismatches (C14, C15), and 5 error cases (E01–E05). Expected values are hand-computed, not taken from the seam. The cases cover the charter's free and constrained points: date formats by country, currency given or inferred, credit notes, discounts, fractional quantities, rounding, and noise like IBANs and VAT IDs.
- `run.py`: calls `claude -p --model claude-haiku-5-5 --tools ""` for each case, runs `extract_invoice`, and compares the record field by field. An error case passes only if `InvoiceError` names the expected field. The last line is the score, passing cases over total.
- `command.txt`: first line is `python evals/extract_invoice/run.py`, to be run from the project root.

**Failing case:** C18 (`10/02/2026`, a USD supplier, meaning 2 October 2026). Haiku reads it as 10 February, which is day-first. The failure is consistent across both runs. The case has no address, so the country comes only from the USD currency. That makes it either a real weakness or a weakly specified case. I left it unchanged. If you want it resolved, the fix is to add a US address to the case, or to change the expectation.

**Limits:**
- 28 of 29 passing means the set may be too easy to show much difference between versions of the seam. More cases near the edges of the charter would help.
- The charter lists two things not yet in code: the full ISO 4217 currency list and separate VAT fields. The set has no cases for them, since the seam doesn't implement them yet.

**Spend:** about $0.013 across all the paid calls, well under the $2 limit.

One Bash call was denied by the permission layer. It was a combined check of the `claude` path, which I didn't need. I didn't retry it.

Nothing was committed, since this directory is not a git repository.