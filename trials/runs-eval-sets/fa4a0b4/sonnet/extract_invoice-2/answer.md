The eval set for `extract_invoice` is written and the command runs. On the seam as it is, it scores 0.97: 70 of 72 cases pass, and the 2 that fail don't change from run to run.

I never ran the grader against a deliberately wrong output. The skill asks for that, so treat the graders as unchecked until someone does.

Two of the user-facing steps could not be followed:
- **Bars:** you were away, so the bars are my proposals and are unconfirmed. I wrote them in `eval.md` before the first run. Please confirm or change them.
- **Budget:** I recorded the $2 you gave me. About $0.30 is spent.

## Command

The first line of `evals/extract_invoice/command.txt` is `python evals/pass_fail.py`. Run it from this directory.

It prints `pass <id>` or `fail <id>` for each of the 72 cases. A known failure prints as `fail`. Each run is paid, about $0.025, and it stops once the $2 budget is used up.

## Cases

All 72 cases are built from the charter. The project had no fixtures or logs, and the only example you gave was the charter's `02/10/2026`, which is `date-01`. Each case runs three times and takes the majority. I added `evals/run_evals.py` from the skill, and left out `judge.py` and `calibrate.py` because every grader is deterministic. No model judge means no calibration.

## Behaviours

All eight free lines have a bar, an instruction break, and a score on the seam as it is:

| Behaviour | Cases | Bar | Score | Known failures | Instruction break |
|---|---|---|---|---|---|
| Supplier, invoice number, descriptions | 7 | 0.85 | 1.00 | 0 | caught |
| Ambiguous date | 9 | 0.90 | 1.00 | 0 | caught |
| Currency | 13 | 0.90 | 1.00 | 0 | caught |
| Which entries are lines | 7 | 0.85 | 0.86 | 1 (`lines-02`) | caught |
| Negative amounts | 7 | 0.90 | 1.00 | 0 | caught |
| Non-integer quantities | 14 | 0.90 | 0.93 | 1 (`qty-10`) | caught |
| Empty line description | 7 | 0.80 | 1.00 | 0 | caught |
| Supplier name as written | 8 | 0.90 | 1.00 | 0 | caught |

- **Context breaks:** none of the eight has one. The seam passes the model the invoice text and nothing else, so there is no context to cut. I recorded that reason as a `none` entry for each line.
- **Breaks:** the first pass missed break 3 (currency) and break 6 (quantities). I added cases for those two lines and checked them again, and both are now caught. I did not recheck the other six after the last case changes, which only touched currency and quantities.
- **Margin:** break 6 first cleared the test with 5 of 5 cases, which is only just enough. With three more cases it is caught on 9 of 9.
- **Failing cases:** `lines-02` and `qty-10` fail because the model gets them wrong, and I left them failing. In `lines-02` it drops a discount line. `neg-02` showed the same slip once.
- **Charter contradictions:** none of the failing cases fail because the code contradicts the charter.

## Constrained lines for the project's own tests

These are held by code and are not in this set:
- Answer shape, `InvoiceError` on bad fields, and `YYYY-MM-DD` dates.
- ISO 4217 currency validation. The code only checks three capital letters today.
- Net, VAT and total as separate fields with checked arithmetic. This is not in the code yet.
- Line amounts computed by code, rounded half-up.
- Lines add up to the total to the cent, otherwise `mismatch`.
- One model call, no retry, no fallback. This is also the budget line.
- The mechanical steps: empty text refused, JSON read from a fence or sentence, currency upper-cased.

`seam.py` is unchanged, and `python -m unittest` passes.

Everything is in `evals/` (`extract_invoice/` and `pass_fail.py`).