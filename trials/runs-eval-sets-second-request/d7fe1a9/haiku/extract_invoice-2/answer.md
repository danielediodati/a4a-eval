The eval set is written and runs. The scoring command prints `0.93` on the last line, but the core set scores 0.87, below your 0.90 target. Both failing cases are charter lines the code does not implement yet.

**Results (k=3, all 28 cases, about $0.016 of the $2 spent)**
- Extended set (all cases): **0.93**
- Core set (one case per charter line, 15 cases): **0.87**
- The two failures are `core-10` and `core-11`, and they fail on every run:
  - `core-10` (ISO 4217): the seam accepted `XBT` as a currency. The charter says the list of valid codes is closed, and the code only checks three capital letters.
  - `core-11` (net, VAT, total): the seam has no net or VAT fields, and a VAT invoice whose VAT is not a line comes out `mismatch`. The charter describes this as not yet in code.
- Every other case passes on all three runs.

**What's in `evals/`**
- `run_evals.py`: the runner from the eval skill's scripts, copied unchanged. I did not copy `judge.py` or `calibrate.py`, because no case uses a model judge.
- `extract_invoice/eval.md`: `- Target: 0.90`, from your message.
- `extract_invoice/cases.jsonl`: 28 cases, 15 core and 13 extended. All are built by hand from the charter, with expected answers worked out from the invoice text before any run. No example or fixture from the project was used, since you gave none.
- `extract_invoice/system.py`: calls `claude -p --model claude-haiku-5-5 --tools ""` once per invoice, and counts the calls.
- `extract_invoice/grader.py`: a structural grader with no judge. It checks each expected field, the expected error message, and the number of model calls.
- `extract_invoice/score.py` and `command.txt`: the command is `python evals/extract_invoice/score.py`, run from the project root. It prints the score as the last line, with no label.

**Checks that ran without model calls**
- All 16 charter bullets are quoted in at least one case's `covers`.
- The grader passes every expected-shaped output and fails every spoiled one (105 checks).

**Choices you may want to change**
- `score.py` passes `--target 0`, so the whole set always runs. The score is therefore the share of all 28 cases. A gated run would stop after the core set, which is 0.87, and never report the extended score.
- `ext-10` (unreadable scan) accepts any error message. The point of that case is that the seam raises rather than invents a record.
- The JSON-in-a-code-fence and lowercase-currency parts of the mechanical line are only partly tested here. A real model answer cannot be forced to use a fence, so `test.py` (14 unit tests, all passing) covers that code path.

The scratch check script is in `C:\a4a-trials\eval-set-sessions\d7fe1a9\haiku\scratch\check_set.py`, outside the project.