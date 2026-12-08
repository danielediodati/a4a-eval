The eval set is written and the command works, but it isn't fully finished by its own standard: **one of the 16 breaks is still missed**. I proposed the bars myself because you were away, so please confirm or change them.

`evals/extract_invoice/command.txt` holds `python evals/extract_invoice/print_cases.py`. I ran it as written: it printed 126 lines, 120 `pass` and 6 `fail`. The project's 14 unit tests pass and `seam.py` is as I found it.

**What the set found**
- **Charges get dropped.** Haiku 5.5 often leaves delivery, freight, handling or discounts out of the lines, mostly when they sit below a subtotal. Those invoices come out as `mismatch` and go to a clerk.
- **It guesses an unknowable date.** Given `02/10/2026` with no country or language clue, it picks one and the record comes out `ok`.

**Results**

There are 126 cases, all built from the charter; the project holds no real invoices. Scores are from the last full run before the check of the command. A "break" is a deliberate worsening of the prompt (instruction) or of the invoice text (context) that the set should detect. "Known failures" didn't pass all 3 runs, so they are left out when comparing versions.

| Behaviour | Score / proposed bar | Known failures / comparable cases | Instruction break | Context break |
|---|---|---|---|---|
| Supplier, number, descriptions | 1.00 / 0.90 | 0 / 13 | caught | caught |
| Ambiguous date | 0.88 / 0.85 | 2 / 14 | caught | caught |
| Currency | 0.97 / 0.95 | 2 / 28 | caught | caught (only just) |
| **Which entries are lines** | **0.80 / 0.90, below** | 6 / 24 | **missed** | caught |
| Negative amounts | 1.00 / 0.90 | 0 / 8 | caught | caught |
| Non-integer quantities | 1.00 / 0.90 | 1 / 12 | caught | caught |
| Empty description | 1.00 / 0.80 | 0 / 8 | caught | caught |
| Supplier name as written | 1.00 / 0.85 | 0 / 8 | caught | caught |

**Before you rely on it**
- **The missed break:** I told the model to list only "the products and services bought", and no comparable case went from pass to fail. So the set might not notice a mild prompt change of that kind. I didn't make the break harsher to force a catch.
- **Cases added after seeing results:** I added cases where breaks were missed or too few cases could be compared. None was removed or had its expected answer changed.
- **Scores depend on the mix:** the lines behaviour scored 0.38 on its first 8 cases and 0.80 on 30, because many later ones are easier. Treat scores as a baseline for comparing changes, not as an accuracy rate on your invoices.
- **Two judgement calls to check:** `date-no-cue` and `id-no-number` expect an `InvoiceError` rather than a guess. The charter doesn't say this outright.
- **How the model is called:** `claude -p` with no tools, local customisations off, and the system prompt replaced by "You are a helpful assistant." If production calls it differently, results may differ.

**Left for your unit tests**

The eval set doesn't cover the charter's constrained lines or its budget:
- the answer's shape and the `InvoiceError` naming the field;
- ISO 4217 currency codes (**not yet in code**);
- separate net, VAT and total with checked arithmetic (**not yet in code**);
- line amounts computed by code;
- the to-the-cent total check and `mismatch`;
- one model call with no retry or fallback (also the budget line);
- the mechanical steps: empty text refused, JSON read from a fence or sentence, currency upper-cased.

**Cost and running it**

I spent about $1.51 of your $2. Each run of the command makes 378 paid calls, about $0.11, and counts against the same limit, so after about four more runs it will refuse to start. To raise the limit, run this with the new total:

`python evals/run_evals.py --agree-budget <dollars> --note "extract_invoice eval set"`

One of my shell commands was blocked by the permission system because it used a variable; I reran the work with literal paths.

The cases, bars and breaks are in `evals/extract_invoice/`, in `cases.jsonl`, `eval.md` and `breaks.jsonl`.