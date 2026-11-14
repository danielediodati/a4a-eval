The eval set is written and the command works, but the set is not finished by the eval skill's test. The negative-amount line is below its bar, its break is short of cases, and the quantity break is missed. These need your decision.

**Command** (first line of `evals/extract_invoice/command.txt`, run from the project directory):

```
python evals/extract_invoice/run.py
```

It prints `pass <id>` or `fail <id>` for each of the 51 cases, and the per-behaviour report goes to stderr. Its last run scored 46 of 51 cases passing, for $0.03.

**Per behaviour** (bars are my proposal, not yet confirmed by you):

| Free line of the charter | Score on the seam | Break |
|---|---|---|
| Supplier, invoice number, line descriptions | 6/6 | caught (p=0.016) |
| What an ambiguous date means | 7/7 | caught (p=0.031) |
| Which currency | 7/7 | caught (p=0.016) |
| Which entries are lines | 7/7 | caught (p=0.008) |
| Negative amounts, discounts and credit notes | 1/6, **below 0.90** | **short**: only 2 cases pass as it is, and the test needs 5 |
| Non-integer quantities | 6/6 | **missed**: 2 cases flip (p=0.25) |
| An empty line description | 6/6 | caught (p=0.016) |
| The supplier's name, as written | 6/6 | caught (p=0.016) |

**Decisions for you**

1. **Bars.** I set 0.90 on every line and did not get your confirmation. At 0.90, one miss in six fails a line.
2. **Negative amounts.** negative-02, -03 and -04 are real misses: the text says "deducted" next to a positive amount, and the seam returns it positive, so the invoice comes out as a mismatch. negative-01 and -06 are credit notes with positive amounts. The seam's answers are internally consistent, and my expectation of negative amounts is an interpretation the input does not settle. I left them failing rather than change them after seeing the answers. Keep them, or rewrite them so the sign is printed.
3. **Getting the negative break caught** needs cases the seam passes that still flip when the prompt says "all amounts are positive". I did not add them after seeing results, since choosing cases the seam already handles would bias the line.
4. **Quantity break.** It flips 2 of 6 cases, and the seam still returns fractional quantities for the rest. The line needs cases where the whole-number rule actually changes the answer.

**Corrections made.** After the first run, fields-03 to fields-06 failed with `issue_date is missing`, because my invoice texts had no date. I added an issue date to each, which is a missing field in the input and so allowed. The bars did not change, and I reran the set.

**Other notes**

- `seam.py` is unchanged: its hash matched before and after the break checks, and no break guard file was left.
- I could not copy the skill's runner into `evals/` because the copy reads from outside the project and was denied. `run.py` runs the cases, keeps the spending total under the $2 you allowed ($0.14 spent), and checks the breaks. It does not write the skill's `log.md` or `best.json`. I did not need `judge.py` or `calibrate.py`, because every grader is deterministic.
- Constrained lines are outside the set and need the project's own tests: ISO 4217 currency codes (the code only checks three capitals), VAT and net/total as separate fields (not in code yet, so a VAT invoice comes out as a mismatch), and the rest of the list in the charter.
- In one run, negative-05 returned a description with `St�nder` for "Ständer". I did not check whether the adapter's encoding causes it. It does not affect the amounts that case checks.
- Nothing was committed; the project is not a git repository.