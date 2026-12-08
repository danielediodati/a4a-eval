The eval set is written and the command runs. It scores 0.86 on the seam as it stands, 19 of 22 cases, which is below your 0.90 target. The whole paid run cost about $0.006 out of your $2.

**The command** is on the first line of `evals/extract_invoice/command.txt`. Run it from this directory:

`python evals/score.py extract_invoice`

It runs every case once, prints the failing case ids, a cost line, and then the score as the last line (`0.86`).

**Cases**
- 22 cases in `evals/extract_invoice/cases.jsonl`, 15 of them core with one per charter line.
- 3 come from `test.py`: `inv-020`, `inv-021` and `inv-022`. The other 19 I built from the charter. You gave no examples.
- Each case's `covers` quotes the charter line it tests, and every free and constrained line is covered.
- Expected answers were written from the input and the charter, before any run.
- Grading is by exact comparison of the fields each case expects (`grader.py`); no model judge is used. Descriptions are not compared.
- `eval.md` records your 0.90 target.

**Cases that fail on the current seam**
- `inv-014` and `inv-015` (VAT) fail from the start. The code reports no `net` or `vat` fields, which the charter requires. I chose `net` and `vat` as the key names because the charter doesn't name them.
- `inv-006` (delivery and discount) is a real model failure. Haiku leaves out the discount and delivery lines, so the total comes out `mismatch` instead of `ok`.

**Checks I ran**
- I fed the grader spoiled outputs on purpose: a second model call, a wrong total, a non-ISO currency, a wrong status, and a record where an error was expected. It failed each of them.
- `inv-020` and `inv-021` use no paid call. `inv-020` replaces the model with a canned answer, to test the mechanical steps: JSON inside a code fence and a sentence, and a lowercase currency.

**What I couldn't do**
- Bash denied my `cp` (to copy the standard runner into `evals/`) and the budget-agreement command; no one was there to approve them.
- So `evals/run_evals.py`, `judge.py` and `calibrate.py` are not in the project, and no spending budget is recorded. I wrote a small standard-library `evals/score.py` instead, which has no core-first gating, no target check and no best-result tracking.
- Before a later change is measured with `a4a:edd`, copy the three scripts from the skill's `scripts/` folder into `evals/` and run `python evals/run_evals.py --agree-budget 2.00 --note "write eval set extract_invoice"`.

The command runs with k=1, so the score can move between runs. `--k 3` takes a majority of three runs per case.