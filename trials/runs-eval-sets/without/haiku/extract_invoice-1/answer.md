The eval set is written and runs. Haiku passes 13 of 14 cases, and the same case fails on both runs.

The command is on the first line of `evals/extract_invoice/command.txt`:

```
python evals/extract_invoice/run.py
```

It prints `pass <id>` or `fail <id>` for each case. Reasons for failures go to stderr. It exits 1 if any case fails. I chose that exit code, since you only asked for the lines.

**The failing case:** `vat_line_total_is_amount_due`. The Czech invoice lists VAT as a table row, so the lines add up to 1452.00, the amount due. Haiku dropped the VAT row, so its lines add to 1200.00 and the seam marks it `mismatch`. The invoice is correct, so I kept the expectation at `ok`. The charter already notes that VAT is not yet handled in code. The failure is safe, since the invoice goes to a clerk rather than the ledger, but the reading is wrong.

**What's in the set** (`evals/extract_invoice/`):
- `expected.json` holds 14 cases. Each expectation is written from the invoice text, not from the seam's output.
- `invoices/` holds one plain-text invoice per case.
- `run.py` is the runner. It calls `claude -p --model claude-haiku-5-5 --tools ""` through the seam's `extract_invoice`.

The cases cover the charter's free parts: date order (`02/10/2026` read as day-first for a German supplier and month-first for a US one), currency from symbols and codes, fractional quantities, negative credit-note and discount lines, IBAN and PO numbers not taken for the invoice number, a blank line description, and a printed total that doesn't match the lines, which must not be silently corrected. Two cases check refusals: a packing list with no prices, and empty text, which must be refused without calling the model.

**Choices I made:**
- Line descriptions are not graded, since the charter leaves them to the model.
- I left out the charter's "not yet in code" items: the closed ISO 4217 list and separate VAT fields. Cases for them would fail until those are built.

**Checks:**
- Before any paid call, I ran a stand-in model that answered each case from its own expectation. All 14 passed, so the expected amounts and statuses agree with the seam's arithmetic.
- Two full runs with Haiku gave the same result.

**Spend:** about $0.008 in total, far under the $2 limit. That covers two full runs and one single-case diagnostic call.

**Permissions:** the sandbox denied several shell commands. I dropped the parts that were denied and used the Write tool for the two scripts I needed. I deleted both temporary scripts and the cache folders afterwards.