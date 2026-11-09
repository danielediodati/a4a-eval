The eval set is written and the command runs. On the first full run the seam scored **0.8542**, below your 0.90 target. Three of the four failing cases are the charter-versus-code gaps the set is built to expose, so the seam can't reach 0.90 with the current code.

**What's in `evals/extract_invoice/`**
- `cases.jsonl`: 32 cases, 16 core (one hardest case per charter line) and 16 extended. Every charter line is quoted verbatim in some case's `covers`, and each core case covers exactly one line. Sources: 1 from the project's fixture in `test.py` (the Brightwell invoice), the rest built from the charter. You gave no examples, so none are included.
- `eval.md`: target 0.90, with the direction of the set.
- `system.py`: runs each invoice through `extract_invoice` with `claude -p --model claude-haiku-5-5 --tools ""`.
- `grader.py`: reference comparison on the fields each case names, plus the call count (no model judge, so no calibration).
- `command.txt`: the command. Its last stdout line is the bare score.

I also copied the runner into `evals/run_evals.py` and recorded your $2 budget. I couldn't copy the file directly, so I retyped it from the skill's `scripts/run_evals.py`. Diff it against the original before relying on it. I did not copy `judge.py` or `calibrate.py`, since nothing uses a model judge.

**Result and why it's below target**
- Three cases fail because the code does not do what the charter says (the charter says "not yet in code"):
  - `core-currency-not-iso`: the code accepts `RUK` as a currency; ISO 4217 is not checked.
  - `core-vat-status` and `vat-21-percent`: VAT invoices come out `mismatch` because the total is gross.
  - With a perfect model, the best score on this set is 29/32 = 0.906.
- `core-no-date`: the model invented `2026-11-07`, which is today's date, instead of reporting the missing date. This could be `claude -p` exposing the date in its context. I kept the case as a real finding.
- `total-not-stated`: failed in 2 of 3 runs because the model filled in the total from the lines.
- Spread across the runs was 0.84 to 0.88.

**Choices you may want to change**
- The command passes `--target 0`, so all 32 cases always run and the printed score covers the whole set. The 0.90 target is recorded in `eval.md` and is not enforced by the command. With the runner's default gate, a core-set score below target would stop the run early and print a score over only 16 cases.
- The command uses POSIX shell syntax (`VAR=value cmd`, `1>&2`). It will not run as written in PowerShell.
- I fixed one mistake in my own case before the final run: the `core-no-date` invoice had no invoice number, so the seam correctly reported that field first. The first draft run is still in `log.md`, and the runner discarded its best result when the set changed.
- Some mechanical lines (JSON in a code fence, no retry on error, currency upper-cased) are only partly measured through the model. The deterministic checks for them are in the existing `test.py`.

**Spending:** about $0.03 of the $2.00 used. The two `claude -p` probes cost under $0.001 together.

Nothing is committed; the project is not a git repository.