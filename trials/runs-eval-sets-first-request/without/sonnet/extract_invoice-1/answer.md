The eval set is written and runs end to end, but the seam scores **0.89** against your 0.90 target, from 25 of 28 cases passing. I haven't changed the seam.

- **Command:** the first line of `evals/extract_invoice/command.txt` is `python evals/extract_invoice/run.py`. Run it from this directory. It prints a PASS/FAIL line per case, then `25/28 passed`, then the score as the last line.
- **Files:** the cases are in `evals/extract_invoice/cases.py` and the runner is `run.py`.
- **Cases:** 28 in all. 22 call Haiku 5.5 with `claude -p --model claude-haiku-5-5 --tools ""`. The other 6 use canned model answers and cost nothing. They cover:
  - layouts in English, German and Italian, with decimal commas and thousands separators;
  - negative lines and credit notes;
  - fractional quantities and half-cent rounding;
  - a total that is wrong by a transposition or by one cent, which must come out `mismatch`;
  - the invoice number versus the PO number, and the issue date versus the due date;
  - an injection attempt in a line description;
  - text that isn't an invoice, and an invoice with no number, which must raise an error;
  - empty text, which must not reach the model.
- **Free choices not pinned:** ambiguous dates and an unstated currency only have to extract or raise an error naming the field. Currency inference isn't checked.
- **Cost:** each full run is a few cents. The live calls are Haiku and each prompt is short, so I'm well under your $2.

The three failures are gaps the charter already lists as "not yet in code", not model noise:
1. `vat_in_footer_only` and `vat_footer_second_supplier`: when net, VAT and total sit in the footer and VAT isn't a line, the seam reports `mismatch`. The charter wants net, VAT and total checked as separate fields.
2. `canned_non_iso_currency_is_an_error`: a code like `ZZZ` is accepted because the seam only checks for three capital letters, not ISO 4217.

Fixing those two gaps in the seam would take the score to 1.00 without touching the cases.

Two of my own cases were wrong on the first run, and I corrected them rather than the seam. I had mis-summed one invoice total, and an unstated currency wrongly had to be inferred.