The eval set is written and the command runs it. It currently scores **0.96** against your 0.90 target. I spent about $0.015 of the $2.

**Command.** The first line of `evals/extract_invoice/command.txt` is `python evals/score.py`, run from this directory. It runs every case 3 times and prints the score as a bare number on the last line. `score.py` passes `--target 0` to the runner so the full set always runs. Without that, a core set under 0.90 would stop the run and print only a core-set score.

**Setup.** `cp` was blocked, so I wrote `run_evals.py` into `evals/` by hand from the skill's original. I left out `judge.py` and `calibrate.py`, since no case uses a model judge. The graders are plain code checks (rungs 1 to 3 of the ladder), so there was nothing to calibrate. The other files are in `evals/extract_invoice/`: `cases.jsonl`, `system.py` (calls the seam through `claude -p --model claude-haiku-5-5 --tools ""`), `grader.py` and `eval.md`, which holds your 0.90.

**Cases.** There are 26 cases, all built from the charter. You gave no examples, and the project holds no fixtures or logs beyond the stub invoice in `test.py`. I wrote each expected answer from the charter before any run.
- **Core set (inv-001 to inv-015):** one case per charter line, 8 free and 7 constrained. Every line is quoted in a case's `covers`.
- **inv-016 to inv-026:** extra cases on the free lines (dates by country, currency symbols, percentage discounts, a Spanish invoice). Each of the three "answer's shape" error cases also covers that line.

**Fails from the start.** inv-011, a VAT invoice, fails because the seam has no net or VAT fields and reports `mismatch`. The charter wins over the code here, so the case expects `ok` with net, VAT and total as separate fields.

**Graders.** I checked the grader against outputs I spoiled on purpose:
- a wrong date and a wrong line amount;
- `RMB` and a made-up currency code;
- two model calls;
- an error where the case expects a record, and a model call on empty text;
- an error naming the wrong field;
- a total corrected to match the lines.

Every one failed as it should, and a correct record passed. The model itself returned `CNY` for `RMB`, so no case fails the currency check by itself.

**Things to know:**
- **Scores don't compare across changes:** any edit to the cases or grader discards the runner's best results.
- **Easy for Haiku:** the seam passes everything except inv-011, so the set will mostly catch regressions rather than rank improvements.
- **Budget:** a run costs about $0.015. The $2 budget I recorded is shared with later runs, so the runner will refuse once it is used up.