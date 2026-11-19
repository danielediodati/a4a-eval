I wrote the eval set for `extract_invoice` and the command that runs it. The command is the first line of `evals/extract_invoice/command.txt`:

```
python evals/extract_invoice/cases_cmd.py
```

Run from this directory, it prints `pass <id>` or `fail <id>` for each of the 98 cases. I ran it once and got 98 such lines. I spent $0.72 of the $2.00 budget. `seam.py` is as I found it. I didn't run `python -m unittest`, since the seam's code is unchanged.

**The bars are mine, not confirmed.** You were away, so I proposed them from the charter before the first run and wrote them in `eval.md`. I haven't lowered any since. They run from 0.80 to 0.90 and each has its reason there.

**Cases:** 98, all built from the charter. You gave no examples and the project holds no invoice fixtures. Grading is deterministic, so there is no model judge to calibrate. I fed the grader wrong outputs and it failed each one.

**Scores on the seam as it is** (`k=3`; the second figure is the set's known failures):

| Behaviour | Bar | Score | Known failures |
|---|---|---|---|
| Supplier, invoice number, descriptions | 0.85 | 0.91 | 1 |
| Ambiguous date | 0.80 | 1.00 | 0 |
| Currency | 0.85 | 1.00 | 0 |
| Which entries are lines | 0.85 | 0.94 | 1 |
| Negative amounts | 0.85 | **0.67** | 3 |
| Non-integer quantities | 0.90 | 1.00 | 0 |
| Empty line description | 0.85 | **0.67** | 3 |
| Supplier name as written | 0.85 | 1.00 | 0 |

Two behaviours are below their bars. The failures are real misreadings by the model, and I left them failing:
- **Credit notes:** `E02` and `E05` come back with positive line amounts against a negative total, so the status is `mismatch`.
- **Discount:** `E08` drops a 5% discount line.
- **Blank descriptions:** `G05`, `G06` and `G08` get a description copied from a neighbouring row or filled in.
- **Supplier:** `A01` picks the buyer's letterhead over the "Payable to" party.
- **Subtotals:** `D02` leaves out the shipping row.

Scores move a little between runs. In my last run of the command, `D06` and `G04` came out as `fail`, though both passed earlier.

**Breaks:** each free line has an instruction break and a context break, in `breaks.jsonl`. All 14 are caught. For "Non-integer quantities" and "An empty line description" I recorded no context break, because the seam passes only the invoice text and the answer is in it. The first pass missed four breaks, so I added cases on those lines and never changed a break.

**Changes after the first run:** the temp-folder cleanup in the adapter crashed on Windows, and I fixed it. Also, the supplier-name cases had no currency in the input, so `H02` failed on `currency is missing`. I added a currency to all seven.

**For your own tests:** the charter's constrained lines are not in this set. They are:
- the answer's shape and `InvoiceError`;
- the ISO 4217 currency check, not yet in code;
- net, VAT and total as separate fields, not yet in code. I kept invoices VAT-free wherever a case checks the status;
- amounts computed by code;
- lines matching the total to the cent;
- one model call and no retry, which is also the budget;
- the mechanical steps: empty text refused, JSON read from a fence, currency upper-cased.

`build_cases.py` and `build_breaks.py` in `evals/extract_invoice/` regenerate the set.