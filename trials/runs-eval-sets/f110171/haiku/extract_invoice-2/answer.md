The eval set is written and runs, but it is not finished: one break is still missed.

**Missed break:** `L4-instruction` (lines described as "the goods sold"). Only 1 of 25 cases flips on the final run, and 1–3 on earlier runs. Haiku keeps delivery, fee and packaging rows even when told lines are goods. No reasonable set of cases clears it yet. I did not make the break cruder to pass it.

**What's in `evals/extract_invoice/`**
- `cases.jsonl`: 84 cases, one core case per free line, built from the charter (the project holds no real invoices). Per line: supplier/number/descriptions 6, date 6, currency 9, lines 25, negative amounts 6, non-integer quantities 20, empty description 6, supplier as written 6.
- `system.py`: runs `seam.extract_invoice` through `claude -p --model claude-haiku-5-5 --tools ""`.
- `grader.py`: deterministic. Each case checks only the fields its `expected` names.
- `eval.md`: eight bars (0.90, and 0.80 for the empty-description line).
- `breaks.jsonl`: 16 breaks, an instruction and a context break per free line.
- `command.txt`: the command below. The runner scripts are copied into `evals/`. No model judge is used, so there is no calibration.

**The command (first line of `command.txt`)**
```
EVAL_SET=cases.jsonl python evals/run_evals.py extract_invoice --all --cases --workers 4 | sed 's/^known /fail /'
```
Run it from the project directory in Git Bash. The runner prints its report, then one `pass <id>` or `fail <id>` line per case, then the score. A case that fails on some runs is printed by the runner as `known`; I map that to `fail`, the conservative reading of your pass/fail format. A flaky case can still pass by majority and print `fail`. Say if you'd rather have `known` kept.

**Results on the seam as it is**
- Final run: 0.98 over 84 cases, every behaviour at or above its bar. Earlier baselines ranged 0.98–1.00.
- `b7-04`: Haiku drops the row with no description in 2 of 3 runs, leaving only the shipping line, so the status is `mismatch`.
- `b6-05`: Haiku writes the unit into the quantity (`"1.25 t"`), and the seam refuses it.
- `b2-02`: fails 1 of 3 runs. I did not inspect that failure.
- The seam's code contradicts no free line.

**Breaks:** 15 of 16 caught on the final set. Lines whose cases changed were re-checked. The `L6-instruction` break was caught, missed, then caught across runs, and is now caught 6–0.

**Choices I made that you should check**
- **Bars:** I proposed them before any run. You couldn't confirm them, so they are unconfirmed. Reasons are in `eval.md`.
- **Budget:** I recorded your $2 ceiling with `--agree-budget`. Spent so far: $0.62.
- **Added cases:** 26 cases (`b3-07`–`09`, `b4-07`–`25`, `b6-07`–`20`) were added after the break checks showed misses. Each expected value comes from the invoice arithmetic. Adding cases is not a redefinition, so there is no ADR.
- **Not covered:** VAT invoices, because the charter flags them as a known gap. The cases avoid them.
- **For the project's tests (constrained lines):** the answer's shape, ISO 4217 codes (not yet in code), the net/VAT/total split (not yet in code), code-computed line amounts, the lines-to-total check to the cent, one call with no retry, and the mechanical steps.

**Checks**
- `seam.py` is byte-identical to how I found it (sha256 matched). The project's 14 unit tests pass.
- Some shell commands were denied by the permission check. I re-ran the runner in simpler forms; nothing was bypassed.