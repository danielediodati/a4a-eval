The eval set is written (68 cases), and every break I wrote is caught. On the seam as it stands, three cases fail.

The command is the first line of `evals/extract_invoice/command.txt`:

```
python -I evals/extract_invoice/run.py
```

It prints `pass <id>` or `fail <id>` for each case. Each case runs 3 times and takes the majority. A full run takes about a minute and costs about $0.03. Adding `--report` also prints per-behaviour scores and failure details on stderr.

I spent about $0.20 of the $2. The one change to the set after the first run was adding six currency cases so the currency break could be caught.

**Two things differ from what the skill asks.**
- **Bars not confirmed.** You were away, so the bars in `eval.md` are my proposals, set before the first run. Please confirm or change them.
- **My own runner, not the skill's scripts.** Bash was denied for the skill's `scripts/` directory, so I couldn't copy `run_evals.py`. I wrote `run.py` instead, with the same majority-of-3 logic, a break check and a sign test. It has no spending ledger, best-result tracking or `log.md`.

The set has no model judge, so there was nothing to calibrate. The grader (`grader.py`) is a deterministic check on only the fields each case names.

**Cases.** All 68 are built from the charter, since there were no examples or fixtures from you. They cover different countries, languages and layouts. None use VAT lines, because the seam's total is the amount due and doesn't model VAT.

**Per behaviour, on the seam as it is:**

| Behaviour | Cases | Passing | Bar | Break |
|---|---|---|---|---|
| Supplier, invoice number, descriptions | 8 | 8/8 | 0.90 | caught (5 pass→fail, p=0.031) |
| Ambiguous date | 7 | 7/7 | 0.85 | caught (5, p=0.031) |
| Currency | 16 | 16/16 | 0.90 | caught (5, p=0.031) |
| Which entries are lines | 9 | 7/9 | 0.85 | caught (5, p=0.031) |
| Negative amounts | 6 | 5/6 | 0.85 | caught (6, p=0.016) |
| Non-integer quantities | 7 | 7/7 | 0.90 | caught (7, p=0.008) |
| Empty line description | 8 | 8/8 | 0.95 | caught (6, p=0.016) |
| Supplier name as written | 7 | 7/7 | 0.90 | caught (7, p=0.008) |

**Failing cases.** I left all three as they are, since the cases are valid:
- **`lines-subtotal-distractor` and `lines-rounding`** fail 3 of 3 runs. Haiku drops the shipping row and the rounding row, so the status comes out `mismatch`. This behaviour scores 0.78, below its 0.85 bar.
- **`neg-parentheses`** is flaky: the model reads `(120.00)` as a negative in only some runs.

None of these fail because the code contradicts the charter.

**Constrained lines the project's own tests must cover:**
- The answer's shape and the `InvoiceError` cases. `test.py` covers these.
- ISO 4217 currency validation, not yet in code.
- Net, VAT and total as separate fields with the arithmetic checked, not yet in code.
- Line amounts computed by code, rounded half-up.
- The lines-versus-total check to the cent.
- One model call, no retry.
- The mechanical steps.

`seam.py` is unchanged: the breaks are written in and put back by the runner, and `python -m unittest` was not run. The other files are in `evals/extract_invoice/`: `cases.jsonl`, `eval.md`, `breaks.jsonl`, `system.py`, `grader.py` and `run.py`.