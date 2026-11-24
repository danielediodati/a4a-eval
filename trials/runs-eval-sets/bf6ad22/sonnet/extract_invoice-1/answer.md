The eval set for `extract_invoice` is written, 115 cases, but two of its eight behaviours are below the bars I proposed, and you haven't confirmed any of the bars. I proposed them in `eval.md` before the first run, because you weren't around to confirm.

The command is the first line of `evals/extract_invoice/command.txt`. Run it from the project directory:
```
python evals/run_cases.py extract_invoice
```
It prints `pass <id>` or `fail <id>` for every case. A case passes when it passes on the majority of its 3 runs. The runner's own report goes to stderr. I ran it end to end and it printed one line per case.

I spent about $0.85 of the $2.00. A call to Haiku 5.5 costs about $0.0003. `seam.py` is unchanged, and `python -m unittest` still passes.

## Cases
- **Sources:** 1 case comes from the project's fixture (the Brightwell invoice in `test.py`), and 114 were built from the charter. You gave no examples.
- **Grading:** it is deterministic. A case names only what it checks, such as supplier, invoice number, date, currency, line count, quantities, amounts, total or status.
- **Judge:** there is no model judge, so nothing needed calibrating. The grader has been seen to fail outputs on the cases below.
- **Ask cases:** two cases expect an `InvoiceError`, one for a date and one for a currency with no cue in the text. A record given in their place counts as confidently wrong, which is a double failure.
- **Corrected cases:** I corrected only three cases, `inv-l1-01`, `inv-l1-06` and `inv-l1-08`, whose text had no date, so the seam rightly raised "issue_date is missing".

## Per behaviour
The score is the last run of every case. "Compare" is the number of cases that pass on every run and so can show a change made things worse.

| Behaviour | Bar | Score | Cases (compare / known failures) |
|---|---|---|---|
| Supplier, invoice number, line descriptions | 0.90 | 1.00 | 25 (25 / 0) |
| Ambiguous date | 0.85 | 0.86 | 14 (13 / 1) |
| Currency | 0.85 | **0.79, below bar** | 14 (12 / 2) |
| Which entries are lines | 0.85 | 0.86 | 14 (10 / 4) |
| Negative amounts | 0.90 | **0.71, below bar** | 14 (10 / 4) |
| Non-integer quantities | 0.90 | 1.00 | 16 (16 / 0) |
| Empty line description | 0.80 | 0.91 | 11 (10 / 1) |
| Supplier name as written | 0.90 | 1.00 | 7 (7 / 0) |

The two bars missed are real seam failures, so I left them failing:
- **Currency:** Haiku answers USD for a Hong Kong `$` invoice. It also guesses a currency, and guesses a date, where I expect a refusal.
- **Negative amounts:** the model drops a discount in parentheses. It writes a credit note's lines positive while the total is negative. It leaves `quantity` empty on discount rows, which raises `InvoiceError` (`inv-l5-02`, `inv-l5-07`).

Some cases pass on some runs and fail on others; these are the known failures.

## Breaks
Every break is caught. The runner puts the code back after each one.

| Behaviour | Instruction break | Context break |
|---|---|---|
| Supplier, number, descriptions | caught (8 cases fail) | caught (19) |
| Ambiguous date | caught (8) | caught (13) |
| Currency | caught (6) | caught (12) |
| Which entries are lines | caught (6) | none |
| Negative amounts | caught (9) | none |
| Non-integer quantities | caught (9) | none |
| Empty line description | caught (8) | none |
| Supplier name | caught (7) | caught (7) |

- **Context breaks:** the context break cuts the letterhead block, everything before the first blank line. For the four lines marked none I recorded the reason instead: the seam passes only the invoice text, and each of those lines is read from the body, which the case writes.
- **Replaced break:** the supplier/number/description instruction break was swapped once. Two wordings that loosened the supplier and invoice-number keys turned 0 and 3 cases to fail, because Haiku reads those fields correctly anyway. The line's instruction break now narrows `description` to the item code. I added six description cases first, since only 2 of the line's cases checked descriptions.
- **Not rerun:** after the last case additions I reran only the breaks on the supplier/number/descriptions and which-entries-are-lines behaviours, which are the lines whose cases changed. The earlier "caught" results for the other lines still stand because their cases did not change.

## For the project's own tests
The set deliberately skips the constrained lines, so these need unit tests:
- the answer's shape and the `InvoiceError` naming the field;
- currency checked against ISO 4217 (the code only checks three capital letters);
- net, VAT and total as separate fields (not yet in the code);
- line amounts computed by code, rounded half-up;
- lines adding up to the total to the cent;
- one model call, no retry, no fallback;
- the mechanical steps (empty text refused first, JSON read from a fence or sentence, currency upper-cased);
- the budget of one model call per invoice.

Everything is in `evals/`: the runner and `run_cases.py`, and under `extract_invoice/` the cases, `system.py`, `grader.py`, `breaks.jsonl`, `eval.md` and `command.txt`.