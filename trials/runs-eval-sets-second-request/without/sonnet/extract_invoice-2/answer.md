The eval set and its runner are written, but I couldn't run the live part, so there's no real score yet. The sandbox denied my one test call to `claude -p --model claude-haiku-5-5` because nobody was there to approve it. I didn't try to get around that, and I spent $0 of the $2.

**What's in `evals/extract_invoice/`**
- `command.txt` has `python evals/extract_invoice/run.py` on its first line.
- `run.py` runs the set and puts the bare score (e.g. `0.85`) alone on the last line of its output. Per-case PASS/FAIL detail goes to stderr, and a `N/M cases pass` line comes just before the score. It calls the model as `claude -p --model claude-haiku-5-5 --tools ""`, with one call per live case. If the model can't be called at all, it exits with status 2 and prints no score, so a broken setup can't pass for a score of 0.
- `cases.py` holds 36 cases built from the charter.
  - **16 live cases** send realistic invoices to the model:
    - Layouts and languages: English, Italian, German, French, a Swiss invoice, yen, and a noisy email wrapper.
    - Dates and currency: day-first versus month-first `02/10/2026`, and currency taken from a symbol.
    - Content the charter allows: discount lines, credit notes and fractional quantities.
    - Checks that must hold whatever the model writes: a wrong printed total must come out `mismatch`, a one-cent difference must be `mismatch`, a VAT invoice must come out `ok`, and a non-invoice must not come out `ok`.
  - **20 canned-answer cases** test the code around the model:
    - Empty text is refused before the model is called.
    - JSON is read from inside a code fence.
    - Bad dates, currencies, supplier and lines are rejected.
    - Line amounts are computed by code and ignore any amount the model supplies.
    - Rounding is half-up.
    - Totals must match to the cent.
    - Free choices (an empty description, an unknown supplier) are accepted.

**What I verified:** I ran the 20 canned cases with a plain `python` call, and 18 pass. The 2 that fail are the invalid-ISO-currency cases (`ABC`, `EUU`), which the charter requires but the code doesn't enforce yet.

**What I expect but haven't seen:**
- **VAT:** the VAT case will probably fail for the same reason, since the charter says net/VAT/total isn't in code yet. The failures are real gaps in the seam, so I left those cases in rather than loosening them.
- **Score:** the live cases are untested against the real model, so the score may fall short of 0.90. I'd expect about 3 failures, which would land around 0.92, but that's a guess. The unchecked part is whether Haiku's answers match my expected values, for example on date interpretation or the non-invoice case.

**To finish:** run `python evals/extract_invoice/run.py` once from this directory where `claude` is allowed. The full set is about 16 short Haiku calls.