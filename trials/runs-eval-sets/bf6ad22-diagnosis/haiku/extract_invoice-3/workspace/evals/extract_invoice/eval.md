# extract_invoice eval set

Seam: `extract_invoice(text, model)` in `seam.py`, with `model` = `claude -p --model claude-haiku-5-5`, no tools.
Charter: `charter.md`. Direction: the seam's free lines, the model's reading of supplier invoices. Each case checks one field, by code.

## Bars

Status: **proposed by the author, not confirmed by the user.** The user was not available to confirm them; they are set before the first run and can be changed by the user's decision (recorded as an ADR).

| behaviour | bar | reason |
|---|---|---|
| supplier | 0.90 | the ledger's supplier is the name as printed; a wrong name misfiles the invoice |
| invoice_number | 0.90 | a wrong number misfiles the payment |
| line_description | 0.85 | descriptions serve the clerk; the case compares the text as written, so a bar below 1 allows wording drift |
| issue_date | 0.90 | a day-month swap posts the invoice to the wrong month |
| currency | 0.90 | a wrong currency misstates the amount |
| lines | 0.90 | a delivery or discount left out of the lines makes the total mismatch |
| negative_amounts | 0.90 | a discount read as positive overstates the invoice |
| quantity | 0.90 | a rounded or misread quantity misstates the amount |

## Behaviours (charter free lines)

- `supplier`, `invoice_number`, `line_description`: "Which text is the supplier, the invoice number, each line's description" and "The supplier's name, as written".
- `issue_date`: "What an ambiguous date means (`02/10/2026`)".
- `currency`: "Which currency the invoice is in (`€`, `EUR`, or nothing stated)".
- `lines`: "Which entries are lines (delivery, discounts)".
- `negative_amounts`: "Negative amounts, for discounts and credit notes".
- `quantity`: "Non-integer quantities (hours, metres, kilos)".

The charter's "An empty line description" line has no cases: the charter and the code both accept any description, so no output of the model is wrong on it.

## Scoring

Each case runs three times; the majority decides pass or fail. A behaviour's score is the share of its cases that pass. A case that does not pass on every run is a known failure (the run prints it on stderr).

## Breaks

`breaks.jsonl`: an instruction break and a context break for each behaviour. An instruction break edits the prompt in `seam.py`. A context break edits the invoice text before the prompt is formatted. Each break runs on its behaviour's cases in a temporary copy of `seam.py`; the real file is not changed. A break is caught when at least five cases that pass on every run of the seam as it is fail on some run under it.

## Files

- `cases.jsonl`: the cases. `covers` quotes the charter line; `source` says where the input came from. The project holds no real invoices (`test.py` has a one-line stub), so every input is built from the charter.
- `breaks.jsonl`: the breaks.
- `run_cases.py`: the runner (`--check`, `--break`, and the default run).
- `budget.json`: the agreed spending and what has been spent.
- `last_run.json`: the last full run, reused by the breaks while `seam.py` and the cases are unchanged.
