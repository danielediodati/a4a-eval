The eval set is written and runs. It has 23 cases: 21 pass and 2 fail. Both failures are gaps the charter marks "Not yet in code", so they are real signals and not eval bugs.

The command is `python evals/extract_invoice/run.py`, on the first line of `evals/extract_invoice/command.txt`. It prints `pass <id>` or `fail <id>` per case. The failure reasons go to stderr as `# <id>: …` lines.

**Cases**
- **Live cases (12):** each calls Haiku 5.5 once, through `claude -p --model claude-haiku-5-5 --tools ""`. They cover:
  - ambiguous dates, one Italian (`02/10/2026`) and one US (`03/04/2026`);
  - currency inferred from `£` and `€`;
  - a discount line;
  - fractional quantities;
  - a credit note;
  - European number format;
  - half-up rounding;
  - a supplier whose printed total disagrees with its lines (must come out `mismatch`);
  - a non-invoice text (must raise `InvoiceError`);
  - a VAT invoice.

  Each live case also checks that exactly one model call was made.
- **Offline cases (11):** these use a scripted model and test the code-side constraints:
  - empty text is refused before any model call;
  - one call, no retry;
  - JSON is read from inside a fence or a sentence;
  - currency is upper-cased;
  - missing fields, bad dates and no lines all raise `InvoiceError`;
  - line amounts are computed by code and ignore any `amount` the model supplies;
  - a one-cent difference gives `mismatch`;
  - an empty description and a negative line are accepted.

**The two failures**
- `vat_invoice_is_ok`: net 200 plus 22% VAT 44 equals a total of 244. The seam compares the lines to the total, so it returns `mismatch` and sends a consistent invoice to a clerk. The charter says net, VAT and total should be separate fields.
- `currency_not_iso_4217_is_error`: the seam accepts `ABC`, because it only checks for three capital letters. The charter says ISO 4217.

**Cost and limits**
- Spend was about $0.01 across one full run of the live cases, well under the $2 budget.
- I ran the whole set only once, so I haven't seen how stable the live cases are across runs. They use unambiguous invoices, and I expect them to be stable.
- The runner calls `python` and `claude` from PATH, and `claude` is already logged in here.