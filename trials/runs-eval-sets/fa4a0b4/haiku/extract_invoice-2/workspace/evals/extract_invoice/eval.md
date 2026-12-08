# extract_invoice eval set

Seam: `extract_invoice` in `seam.py`, model `claude-haiku-5-5` via `claude -p --model claude-haiku-5-5 --tools ""`.
Charter: `charter.md`. Direction: higher is better; a case passes when most of its 3 runs pass.

Run: `python evals/extract_invoice/run.py` (from the project root). `--break all` checks the breaks; `--check` validates the set without calling the model.

## Status: bars NOT confirmed by the user

The user was not available to confirm bars, so these are proposals. They were written after the first run of the set, so they are not the bars-before-first-run the set's process asks for. Each is set at 1.00, the strictest value, so a looser bar cannot be used to hide a result. Confirm or change them before relying on this set.

| Behaviour (charter free line) | Cases | Bar (proposed) | Reason |
|---|---|---|---|
| `supplier` (which text is the supplier; the supplier's name as written) | 7 | 1.00 | A wrong supplier pays the wrong party. |
| `invoice_number` | 7 | 1.00 | The invoice number is the ledger key. |
| `issue_date` (ambiguous dates, by supplier country) | 6 | 1.00 | A day/month swap misdates the payment. |
| `currency` (symbol, code, or nothing stated) | 6 | 1.00 | A wrong currency posts the amount in the wrong money. |
| `lines` (which entries are lines: delivery, discounts, subtotal) | 3 | 1.00 | Wrong lines break the total check and send the invoice to a clerk. |
| `negative_amounts` (discounts, credit notes) | 3 | 1.00 | A sign error inverts a credit. |
| `fractional_quantities` (hours, metres, kilos) | 3 | 1.00 | Rounding a quantity changes the amount. |
| `empty_description` (an empty line description) | 3 | 1.00 | A row without a description must still count as a line. |

## Cases

38 cases, all written from the invoice text and the charter (`source: written from the charter`); none come from real invoices, because the project holds none. Each case checks one behaviour: its `expect` names only that behaviour's fields. Inputs with different right answers per behaviour: e.g. `02/10/2026` is 2 October for a German supplier, 10 February for a US one.

## Known failures (on the seam as it is, 3 of 3 runs)

- `date-01`: a German supplier (Berlin, VAT DE) with `Invoice date: 02/10/2026` comes out as 2026-02-10, not 2026-10-02. The charter says the model sees the supplier's country; the seam misreads it.
- `neg-01`: a credit note with `Returned printer toner | 2 | 45.00 | -90.00` and total `-90.00` comes out as a line amount of +90.00. The sign on the amount is lost.

Both stay in the set, failing. The runner does not yet track known failures across versions.

## Breaks

One instruction break and one context break per free line, in `breaks.jsonl`. All 15 are caught on the seam as it is:

| Line | Instruction break | Context break |
|---|---|---|
| supplier | "the first company name in the text" | company names removed |
| invoice_number | "the first number in the text" | invoice-number lines removed |
| issue_date | "day before month" | supplier's country, legal form and currency lines removed |
| currency | "USD unless the invoice says otherwise" | currency markers and the registered-office line removed |
| lines | "product rows only" | delivery, charges, subtotal, discount lines removed |
| negative_amounts | "Amounts are never negative." | credit, return and discount lines removed |
| fractional_quantities | "a whole number" | the decimal-quantity lines removed |
| empty_description | "skip any row with no description" | none: see below |

`empty_description` has no context break: the row carries everything the behaviour needs, and removing its header would not change what the model must do with an empty description.

Breaks are applied to the prompt or the invoice text the model receives, in memory; `seam.py` is not edited.

## Constrained lines the project's own tests must cover

These are not free, so the set does not measure them:

- The answer's shape and `InvoiceError` on a missing or malformed field (covered by `test.py`).
- ISO 4217 currency codes: the code checks three capital letters only. Not yet in code, per the charter.
- Net, VAT and total as separate fields: not yet in code, per the charter. Today a VAT invoice whose VAT is not a line comes out `mismatch`.
- Line amounts computed by code, rounded half-up to cents; the lines must equal the total to the cent.
- One model call per invoice, no retry.
- Mechanical steps: empty text refused before the model is called; JSON read from a code fence or a sentence; currency upper-cased.

## Runner

`run.py` is a small self-contained runner written for this set. The skill's standard runner was not available in this session. It makes model calls only through `claude -p`, and records spend in `spend.json` (a $2.00 cap across runs). It is not the skill's runner, so the skill's known-failure tracking, calibration and `--note` log are absent.
