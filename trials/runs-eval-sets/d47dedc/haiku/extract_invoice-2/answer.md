The eval set for `extract_invoice` is written, and `evals/extract_invoice/command.txt` holds the command on its first line: `python evals/extract_invoice/run_evals.py`, run from the project root. It prints `pass <id>` or `fail <id>` for each of the 60 cases. The score goes to stderr so stdout stays pass/fail only.

**Result on the seam as it is:** 59 of 60 cases pass, and the score is 0.9833. Spend was $0.20 of the $2 you approved.

- **Below its bar:** fractional-quantities scores 0.89 against a bar of 0.90. `fractional-quantities-04` fails 3 of 3 runs. For `0,5 m³` the model writes the quantity with the unit and a comma decimal, and `seam.py`'s `Decimal` parse raises `InvoiceError`. This is a real failure, so I left the case failing. `-05` failed the same way on an earlier run and passed on the last one.
- **Other behaviours:** all eight meet their bars.

**Breaks:** eight of nine are caught. The break for `issue-date` is missed: its day-first rule is ignored whenever the invoice's own context points to US format, which is the model doing its job. I did not make that break stronger to force a catch; it is recorded as open in `eval.md`.

**What's in the set:**
- Nine behaviours, one per free line of the charter. The charter's first free line (supplier, invoice number, descriptions) is split into three, so each gets its own bar.
- All checks are deterministic. No model judge is used, so no judge calibration applies.
- The set has been run and its breaks checked, but the only grader check is the seam's own failures and the break runs, not a separate per-grader fail test.

**Choices you may want to revisit:**
- **Bars are my proposal, not yours.** You were unavailable, so I set them before the first run, with reasons in `eval.md`. Please confirm or change them.
- **Cases added after the first run.** I added 15 cases, marked `source: added after the first run` and logged in `evals/log.md`, to catch breaks. No bar or break was changed. The first run scored 0.9556 on 45 cases; the added cases are the reason the set went from 45 to 60.
- **Own runner.** The skill's reference files and scripts sit outside the directories I'm allowed to read, so I could not copy them. I wrote `evals/extract_invoice/run_evals.py` myself. It also holds the model call (`claude -p --model claude-haiku-5-5 --tools ""`) and the breaks, which patch the prompt in memory, so `seam.py` is never modified.
- **Not covered:** the charter has no free line for reading the total, so the set doesn't measure it. The constrained lines (ISO 4217 list, VAT, rounding, the arithmetic check, one call, mechanical steps) are code's job and belong in the project's own tests.

Files are in `evals/extract_invoice/`: `cases.jsonl`, `breaks.jsonl`, `eval.md`, `run_evals.py`, `command.txt`, and `spend.json`, which tracks the budget. The run log is in `evals/log.md`.