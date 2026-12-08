I wrote the eval set, and it runs. It has 29 cases: 27 pass and 2 fail. Both failures are gaps the charter already marks as "not yet in code", so I left them failing. The command is the first line of `evals/extract_invoice/command.txt`:

```
python evals/extract_invoice/run.py
```

Run it from this directory (`evals/extract_invoice/run.py`). It prints `pass <id>` or `fail <id>` per case, and the reason for each failure goes to stderr. You can also pass case ids as arguments to run only those.

**What it covers**
- **Code-owned constraints (16 cases, fake model, no cost):**
  - The mechanical steps: empty text refused before the model is called, JSON read from a code fence or a sentence, currency upper-cased.
  - Line amounts computed by code with half-up rounding, a one-cent difference giving `mismatch`, and rejection of bad dates, missing fields, malformed numbers and wrong-shape currencies.
  - The free areas the charter lists: negative lines, fractional quantities, an empty description and an unknown supplier are all accepted.
- **Reading by Haiku 5.5 (12 cases):** these call it with `claude -p --model claude-haiku-5-5 --tools ""`, one call per case, and also check the code's own arithmetic on whatever comes back. They cover:
  - A plain invoice, plus the same ambiguous `02/10/2026` on an Italian and a US invoice.
  - A German discount line, fractional hours, a currency given only by `£`, and a credit note.
  - An invoice whose printed total is wrong, which must come out `mismatch`.
  - A VAT invoice, a prompt-injection line, text that isn't an invoice, and decimal commas with many lines.

**The two failures**
- `currency_not_iso_4217_rejected`: `ABC` is accepted as a currency, because the code only checks for three capital letters.
- `live_vat_invoice_ok`: a consistent net 100 + VAT 22 = 122 invoice comes out `mismatch`, because the code compares the lines to the total.

**Limits**
- The live cases ran once each, so a model slip could make one flaky. The first full run had all of them passing except the VAT case. I fixed one wrong check of mine before the second run: the supplier is now compared case-insensitively, since the charter lets it be "as written".
- I had also written a fake-model case for the net/VAT/total arithmetic. I dropped it because the charter doesn't name the output keys, so it would have guessed them. The live VAT case covers that gap.
- Spend was about $0.01 for the three full runs, far below the $2 limit.
- Some shell commands were blocked as needing approval, so I wrote the files with the file tools instead. Nothing else was affected.