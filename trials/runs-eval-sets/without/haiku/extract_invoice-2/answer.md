The eval set is written and runs. Ten of eleven cases pass. The one failure is a real gap in the seam, not in the model.

**Command** (line 1 of `evals/extract_invoice/command.txt`, run from the project root):
```
python evals/extract_invoice/run.py
```

**Files**
- `evals/extract_invoice/cases.py`: eleven cases, each an invoice text with its expected record or expected `InvoiceError`.
- `evals/extract_invoice/run.py`: calls `extract_invoice` with `claude -p --model claude-haiku-5-5 --tools ""` as the model. It prints `pass <id>` or `fail <id>` on stdout and failure reasons on stderr.
- `evals/extract_invoice/command.txt`: the command above.

**Results (two runs, same outcome both times)**
- Pass: German day-first date, US month-first date, UK ambiguous date read day-first, negative credit line, non-integer quantities, delivery and discount as lines, supplier vs. customer with thousands separators, printed total differing from lines (`mismatch`), line with no description, non-invoice text raising an error, and empty text refused before any model call.
- Fail: `currency_not_iso_4217_is_error`. The invoice says `XYZ`, which is not an ISO 4217 code, and the seam returned `status: ok`. The charter says the closed ISO list is "not yet in code", so this is the known gap. I kept the case so the eval shows it; it will pass once the check is added.

**Spend:** about $0.0055 across both runs, well under the $2 limit. The runner stops paid calls at $2.00 in one run, and each call is capped at $0.25.

**Choices I made**
- The invoices are synthetic. Each expected value can be read off its own text, and I checked the arithmetic by hand.
- I left out the charter's VAT item (net, VAT and total as separate fields). The charter doesn't define the output shape for it yet, so there's no pass criterion to write.
- A case passes only if every expected field matches. Amounts are compared as `Decimal`.

**Blocked commands:** two Bash calls were denied because they needed approval. The first was a `grep`/`ls` check, which I dropped. The second was a run with a trailing `echo "exit=$?"`; I reran the eval without the `echo`, so I didn't capture an exit code, but the stdout above is complete.