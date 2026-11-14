# extract_invoice eval set

Model under test: `claude-haiku-5-5`, called through `claude -p --model claude-haiku-5-5 --tools ""`.
Seam: `seam.py`, `extract_invoice(text, model)`. Charter: `charter.md`.

Direction: a higher score is better. Each behaviour's score is the share of its cases that pass;
a case passes when at least 2 of its 3 runs pass. The set's score is the share of all cases that pass.

## Bars

Proposed by the agent; **not yet confirmed by the user**. Set before the first run of the set.

| behaviour | charter line | bar | reason |
|---|---|---|---|
| supplier-name | The supplier's name, as written | 0.90 | the name is what the ledger files the invoice under |
| invoice-number | Which text is the invoice number | 0.90 | the number is the duplicate check on the ledger |
| line-description | Which text is each line's description | 0.80 | descriptions serve the clerk, not the check, so one miss costs less |
| issue-date | What an ambiguous date means | 0.90 | a day-month swap silently books the invoice in the wrong period |
| currency | Which currency the invoice is in | 0.90 | a wrong currency misstates every amount on the invoice |
| line-entries | Which entries are lines (delivery, discounts) | 0.90 | a missing or invented line makes the lines disagree with the total |
| negative-amounts | Negative amounts, for discounts and credit notes | 0.90 | a dropped minus sign overstates what is owed |
| fractional-quantities | Non-integer quantities | 0.90 | a rounded quantity changes the line amount |
| blank-description | An empty line description | 0.80 | the line's amount still counts; only the description is missing |

## Grading

All checks are deterministic (`run_evals.py`, `grade`): exact match after case-folding and whitespace
collapse for names and numbers; any-of substring for descriptions; numeric multiset equality for
line amounts and quantities. No model judge is used, so no judge calibration applies.
An output that raises `InvoiceError` fails every check of its case.

## Cases

Each case checks one behaviour only. The cases are built from the charter, not from real invoices (the
project holds none). The set has 60 cases: 5 to 9 per behaviour, one `core` per behaviour. Cases
`*-06` to `*-09` were added after the first run, to catch breaks; their `source` says so. No bar was
changed, and no break was changed.

## Breaks

`breaks.jsonl` holds one break per behaviour. A break is applied in memory to the seam's prompt during
its check; `seam.py` is never written. A break is `caught` when the sign test over its behaviour's
cases gives one-sided p <= 0.05 with more cases lost than gained.

Open at the time of writing: `break-issue-date` is `missed` (3 cases lost, 0 gained). The break states
a day-first rule, and the model follows the invoice's own context (country, currency, terms) over it.
