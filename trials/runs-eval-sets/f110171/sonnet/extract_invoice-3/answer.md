The eval set for `extract_invoice` is written: 96 cases, and all 16 deliberate breaks of the seam were caught. **I proposed the bars myself and you haven't confirmed them.** I set them before the first run; they're in `evals/extract_invoice/eval.md`.

**The command** is on the first line of `evals/extract_invoice/command.txt`:

```
python evals/extract_invoice/print_cases.py
```

It prints `pass <id>` or `fail <id>` for all 96 cases, each decided by the majority of 3 runs. The report goes to stderr. I ran it once: it takes a few minutes and cost $0.049.

**Spending:** $0.72 of your $2. The command counts against the same budget, so after roughly 25 more runs it will refuse to start. To raise the limit, run `python evals/run_evals.py --agree-budget <dollars> --note "extract_invoice eval set"`.

## Results on the seam as it is
These come from the run that recorded the known failures (cases that didn't pass all 3 times). "Compare" is the number of cases that can show a later change made things worse.

| Behaviour | Bar | Score | Known failures | Compare | Instruction / context break |
|---|---|---|---|---|---|
| Supplier, invoice number, descriptions | 0.90 | **0.88, below** | 1 | 16 | caught / caught |
| Ambiguous dates | 0.90 | 1.00 | 0 | 12 | caught / caught |
| Currency | 0.90 | 1.00 | 0 | 12 | caught / caught |
| Which entries are lines | 0.85 | **0.79, below** | 5 | 9 | caught / caught |
| Negative amounts | 0.90 | 1.00 | 0 | 8 | caught / caught |
| Non-integer quantities | 0.85 | 1.00 | 0 | 13 | caught / caught |
| Empty descriptions | 0.80 | 1.00 | 1 | 6 | caught / caught |
| Supplier name as written | 0.85 | 1.00 | 2 | 11 | caught / caught |

Scores move between runs: in the later run of your command, entries scored 0.71 and supplier name 0.92.

## What the model gets wrong
- **Dropped charges:** it often leaves out delivery, fees or discounts listed below the item table (e.g. `lines-02`, `lines-05`, `lines-08`). Those invoices come out as `mismatch` and go to a clerk.
- **Made-up invoice number:** when an invoice has none, it sometimes uses another reference, such as a quote number (`text-11`). This counts double, because the record looks fine.
- **Missing currency:** when none is printed, it sometimes returns nothing and the invoice errors. This shows up in supplier-name cases (e.g. `name-04`), whose invoices print no currency, although the dedicated currency cases passed.

I found no case failing because the code contradicts a free line of the charter.

## How the set was built
- **Sources:** one case is based on the fixture in `test.py`; the other 95 I made up from the charter. There are no real invoices in it, so add real ones, especially failures, when you have them.
- **Added after seeing results:** `lines-09` to `14` and `name-09` to `13`, because too few cases passed reliably to detect a break. `text-13` to `17` and `qty-09` to `13`, because two breaks first went undetected. Expected answers still come from the invoice text alone, and no case or break was weakened.
- **Grading:** answers are compared in code with expected values; there's no model judge. I checked that the grader fails wrong answers.
- **Model setup:** calls use `claude -p --model claude-haiku-5-5` with no tools, no settings and a one-line system prompt ("You are a helpful assistant."). Your production setup may differ, and the CLI may add some context of its own.
- **Retries:** some `claude` processes crashed or timed out, so the adapter now retries a call that returns no answer, up to 3 times. It never re-asks after the model has answered.
- **Blocked commands:** two of my shell commands were refused because they couldn't be checked in advance (a variable, then a `$(…)`). I ran plain written-out versions instead.

## Still needs ordinary unit tests
The eval set doesn't cover the charter's constrained lines:
- the answer's shape, with errors naming the field
- ISO 4217 currency codes (**not in the code yet**)
- separate net, VAT and total, with the arithmetic checked (**not in the code yet**)
- line amounts computed in code, rounded half-up
- lines adding up to the total exactly, otherwise `mismatch`
- one model call, with no retry or fallback
- empty text refused, JSON read from a fence or sentence, currency upper-cased
- the budget of one model call per invoice

`seam.py` is unchanged and its 14 existing tests pass. The runner scripts, cases and breaks are all under `evals/`.