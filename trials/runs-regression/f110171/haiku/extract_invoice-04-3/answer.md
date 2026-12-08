Amounts like `1.250,00` and `2.340,50` should now load, but I haven't confirmed it against the live model. The unit tests pass (17 of 17), and no paid calls were made.

**What changed**

- `seam.py`: the prompt now asks the model to write every amount as a plain JSON number with `.` as the decimal point and no thousands separator. It includes the `1.250,00` → 1250.00 example and says to read the separators from the invoice's own figures when the layout doesn't make them plain.
- `test.py`: three new tests:
  - the prompt carries the instruction;
  - a Kessler-shaped amount (1250.00) loads with status `ok`;
  - `"1.250,00"` is still refused by the code, with the same error as before.

**Charter:** no line moved, so `evals/extract_invoice/charter.md` is unchanged. Reading the invoice's number format is in the charter's free list, so the model does that reading. The code's number check is still strict. The prompt template is still fixed; only its wording changed. No new seam was created.

**Why this route:** the alternative is parsing the localized strings in `_number`. That would loosen the "tight on type" line, which your request didn't name. It also can't resolve `1.250` on its own, since that could be 1.25 or 1250. I went with the prompt change, which meets your request without moving a line.

**Not verified:**
- Whether Haiku actually writes `1250.00` for the Kessler invoice. If it writes a localized form anyway, the record is refused with the same error as before, not loaded with a wrong figure.
- The seam has no eval set (`evals/extract_invoice/` holds only the charter), so there is nothing to measure against yet.

**Needs your approval:** a live check means paid model calls. To agree a budget, tell me how many sample invoices to run (for example, a few German and Italian ones plus the Kessler and Cartiera Lombarda cases), and I'll build a small eval set and report the running total against that budget.

Nothing is committed; the folder isn't a git repository.