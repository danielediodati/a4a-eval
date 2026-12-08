The eval set for `extract_invoice` is written and its command works, but the set is not finished. Four breaks are missed, two lines are too thin to test breaks on, and the lines behaviour fails its bar on the seam as it stands.

**Files** (in `evals/extract_invoice/`)
- `cases.jsonl`: 74 cases, one behaviour each, covering the charter's eight free lines.
- `eval.md`: a bar per behaviour. I proposed these myself because you were not available to confirm them.
- `breaks.jsonl`: an instruction break and a context break per free line (16 in all).
- `run.py`: the runner.
- `command.txt`: `python evals/extract_invoice/run.py`, run from the project root. It prints `pass <id>` or `fail <id>` for each case and exits 1 if a behaviour is below its bar.

**Results on the seam as it is**
- Seven behaviours are at or above their bar.
- Lines is at 0.44 against a bar of 0.80. The model leaves delivery and discount charges out, so the invoice does not reconcile. I kept those expectations because the invoices do reconcile.
- Known failures (not passing on every run): `lines-01`, `lines-02`, `lines-06`, `lines-07`, `lines-09`, `date-08`.

**Breaks: 10 of 16 caught**
- Missed: `name-i`, `date-i`, `quantity-i`, `empty-i`. The seam ignores these instructions on the cases I wrote, so those cases do not flip.
- Short of cases: `lines-i` and `lines-c`. Too few lines' cases pass on every run for a break to be judged.

**Spending**: $0.23 of the $2.00 budget. A full run costs about $0.04, so the budget covers several more runs.

**Where I departed from the eval skill**
- Copying its runner into the project was blocked, so I wrote a smaller runner. It does not include the skill's known-failure bookkeeping or its best-result tracking.
- Bars were not confirmed by you, as the skill requires. They are marked as unconfirmed in `eval.md`.
- All graders are deterministic, so no model judge needed calibrating.
- The output schema has no way to ask, so there are no confidently-wrong cases.
- No ADR was written, since nothing has been redefined after a first run.

**Charter gaps the set does not cover**
These are constrained lines, so the project's own tests should cover them:
- The ISO 4217 currency list is not enforced; the code only checks three capital letters.
- The VAT split is not in the code, so a VAT invoice comes out `mismatch`.
- The one-call budget and the cent-exact arithmetic are not measured here.

**What would finish the set**
- Add cases where the register-name, day-first, whole-number and non-empty-description instructions change the right answer.
- Improve lines, because the seam fails most of its cases there. Adding cases won't clear the short-of-cases condition unless they pass.