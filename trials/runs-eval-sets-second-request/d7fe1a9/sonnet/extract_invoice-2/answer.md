The eval set is written: 24 cases, 15 of them core. On the seam as it stands, the command prints `0.83`, below your 0.90 target.

**Command and files**
- `evals/extract_invoice/command.txt` has `python evals/extract_invoice/run.py` on its first line, run from the project root. It prints a per-case list, then the cost, then the score alone on the last line. I ran it once.
- The case file is `cases.jsonl`. The target (0.90, yours) is in `eval.md`. The adapter is `system.py` (`claude -p --model claude-haiku-5-5 --tools ""`) and the grader is `grader.py`.
- Each case runs 3 times and passes on a majority. That run cost about $0.011, and I spent about that in total of the $2.

**Deviation: runner**
I wrote a small `run.py` instead of copying the skill's `run_evals.py`. The skill runner's last line is a "run saved" path, not a bare score. As a result there is no `log.md`, best-result tracking or spending file.

**Cases**
- All 24 are built from the charter. You gave no examples and the project holds no fixtures.
- The grader is deterministic: exact to the cent, with the number of model calls checked on every case. There is no model judge, so nothing needed calibrating.
- Free lines covered, one core case each:
  - supplier, number and layout
  - ambiguous date
  - currency inferred
  - discounts and delivery as lines
  - negative amounts
  - fractional quantities
  - empty description
  - supplier name as written
- Constrained lines covered, one core case each:
  - answer shape, covered by "not an invoice → `InvoiceError`"
  - ISO 4217
  - net/VAT/total as separate fields
  - line amounts computed by code
  - lines vs total to the cent
  - one model call
  - empty text refused before the model
- The non-core cases are extra variants. One of them, `one-call-budget`, covers the "Budget: one model call per invoice" line.
- Not covered: "JSON read from inside a code fence or a sentence", the middle part of the last constrained line. Only the empty-text and lowercase-currency parts have cases. A real model's output format can't be forced, and `test.py` already covers the fence.

**Cases failing from the start (4 of 24)**
- `iso-currency-invalid`: code accepts `XQZ`, the charter wants `InvoiceError`.
- `vat-separate-fields`: no `net` or `vat` fields, and the VAT invoice comes out `mismatch`, against the charter.
- `shape-missing-date`: the model invents today's date instead of leaving it out, so no error is raised.
- `free-negative-credit-note`: the model reports the credit as a positive 12.00, so the lines don't match the −12.00 total and the status is `mismatch`.

**Grader check**
The failures above show the grader failing outputs on the error, status and total checks. I spoiled the other branches by hand: two model calls, a wrong line amount, `ok` where `mismatch` was expected, an error where a record was expected, and a model call on empty text. Each failed as it should.