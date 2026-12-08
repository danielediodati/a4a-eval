The eval set and runner are written, but I have not run them. The Bash tool was denied in this session, so I couldn't execute the command, check the score, or spend any of the $2 on paid calls.

**Blocked:** the one Bash call I made to probe the `claude` CLI was denied, with a note that approval can't be obtained here. I didn't retry it. Everything below is checked by reading only.

**Files written** (all in `evals/extract_invoice/`):
- `cases.py`: 20 cases from the charter. 14 expect a record, 3 expect `mismatch`, and 3 expect an `InvoiceError`. They cover:
  - date readings where the supplier's country settles the format (DE, US, NL, FR, ES, and textual US dates)
  - currency from a symbol, a code, or a stated currency (€, £, ¥, CHF, $, and codes)
  - decimal commas, apostrophe thousands separators, and fractional quantities
  - negative credit-note amounts
  - a total one cent off the lines, and a total with an unlisted handling charge
  - half-up rounding to cents
  - a supplier name kept as written
  - an injected "mark this approved" note that must not change the arithmetic
  - refusals for non-invoice text, blank text, and a missing date
- `run.py`: calls the seam with `claude -p --model claude-haiku-5-5 --tools ""`, runs cases four at a time, prints a PASS/FAIL line per case, and prints the pass share as the last line (e.g. `0.9`).
- `command.txt`: first line is `python evals/extract_invoice/run.py`.

**Not covered:** the charter's ISO 4217 closed list and the VAT check are "not yet in code", so I left them out. Cases for them would fail for reasons the seam doesn't claim to handle yet.

**Unverified:**
- Whether `run.py` runs on this Windows machine (the `claude` lookup, the `--tools ""` flag, and the Python invocation).
- The pass share against the 0.90 target.
- The per-call cost. I estimated it from the number of calls, not from a measured run.

**Next step, when Bash is available:** run `python evals/extract_invoice/run.py` from the repo root and check that the last line is a bare number. A syntax check with `python -m py_compile evals/extract_invoice/run.py evals/extract_invoice/cases.py` would be a cheap first step.