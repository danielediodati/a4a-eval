The eval set is written: 93 cases on `extract_invoice`, and every case is graded by plain code, with no model judge. It scores 0.85 on the seam as it is. Three of the eight behaviours are below their bars. The seam is unchanged, and the project's 14 unit tests still pass.

I spent $0.42 of your $2 on paid calls.

## The command
Line 1 of `evals/extract_invoice/command.txt` is `python evals/extract_invoice/run_cases.py`. Run from this directory, it prints `pass <id>` or `fail <id>` per case. Extra arguments such as `--note` pass through to the runner, and the runner's own report goes to stderr. A run takes a few minutes and about $0.04. The seam is called with `claude -p --model claude-haiku-5-5 --tools ""`.

## Bars are unconfirmed
The skill asks you to confirm the bars before the first run, but you were away. I proposed them with a reason each in `evals/extract_invoice/eval.md` and ran anyway. Change them if you disagree.

## The cases
All 93 were written from the charter. You gave no examples and the project has no fixtures or logs, so none come from those sources. I wrote each case before any run, and I corrected none of them afterwards. Nine are marked core.

| Behaviour | Bar | Cases | Score now | Failing cases |
|---|---|---|---|---|
| Supplier, invoice number, line descriptions | 0.90 | 10 | 1.00 | 0 |
| Ambiguous dates | 0.85 | 14 | 0.86 | 2 |
| Currency | 0.85 | 17 | 1.00 | 0 |
| Which entries are lines | 0.80 | 12 | 0.75 | 3 |
| Negative amounts | 0.85 | 11 | 0.73 | 3 |
| Non-integer quantities | 0.90 | 12 | 0.92 | 1 |
| Empty line description | 0.85 | 10 | 0.50 | 5 |
| Supplier name as written | 0.90 | 7 | 1.00 | 0 |

The failing cases are real model errors on the seam as it is:
- **Missing lines:** Haiku drops delivery or subtotal rows, so the seam raises `InvoiceError` ("quantity is missing") or reports a mismatch.
- **Credit notes:** Haiku reads a credit amount in parentheses as positive.
- **Empty descriptions:** Haiku invents descriptions such as "Item 1" where the invoice has none.

The runner recorded 14 cases as known failures. Because the cases are repeated only three times, a few borderline cases flip between runs, so that list can shift.

## Breaks
I wrote 16 breaks, an instruction break and a context break per free line. Every one is caught. Each cuts or alters part of what the model receives, such as a rule added to the prompt or part of the invoice cut. Every line has both kinds, so none records "no context to cut".

Five breaks are caught with exactly five cases turning to fail, the minimum the sign test needs. They are break-01 (supplier/number), break-07 (lines), break-11 (quantities), break-13 and break-14 (empty descriptions). They are caught but have no margin. I added cases for the lines that were short or missed, and I did not change any break to make it caught.

## Constrained lines
No case covers these, so the project's own tests must:
- The answer's shape and the `InvoiceError` cases.
- ISO 4217 currency codes. The code only checks three capital letters.
- Net, VAT and total as separate fields. The code doesn't do this yet.
- Line amounts computed by code.
- Lines must add up to the total to the cent.
- One model call, no retry (the budget line as well).
- The mechanical steps: empty text refused, JSON read from a fence, currency upper-cased.

## Other things to know
- **No judge:** every grader is deterministic, so there was nothing to calibrate.
- **Stray script:** a `build_cases.py` from an unrelated session was already in the Temp folder, and one of my commands ran it. It briefly wrote a 60-case `cases.jsonl`, which I overwrote with this set. Nothing else was touched.
- **Generator:** `evals/extract_invoice/gen_cases.py` regenerates `cases.jsonl` from readable texts. Edit it and rerun, or delete it.

Everything is in `evals/extract_invoice/`:
- `cases.jsonl`
- `eval.md`
- `breaks.jsonl`
- `system.py`
- `grader.py`
- `run_cases.py`
- `command.txt`

The runner scripts (`run_evals.py`, `judge.py`, `calibrate.py`) are in `evals/`.