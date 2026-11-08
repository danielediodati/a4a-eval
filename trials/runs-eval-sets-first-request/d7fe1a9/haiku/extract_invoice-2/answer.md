The eval set is written and runs. The command prints **0.80**, but that is the score on the 15 core cases only. The 14 extended cases did not run, because the runner runs them only when the core set reaches the 0.90 target.

**What was built** (all in `evals/extract_invoice/`)
- `cases.jsonl`: 29 cases, 15 core and 14 extended. Every case is built from the charter and `seam.py`. You gave no examples, and the project's `test.py` fixture is a stub (`...`), so I did not use it.
- Coverage: each of the 15 free and constrained charter lines is quoted in the `covers` of a core case, and the "Budget" line is covered by an extended case. Each core case covers one line.
- `eval.md`: target 0.90, as you gave it.
- `system.py`: calls `claude -p --model claude-haiku-5-5 --tools ""` once per invoice, and counts calls and cost.
- `grader.py`: deterministic, with no model judge. It checks the named fields, numbers with decimal equality, and at most one call per case.
- `score.py`: runs the runner and prints the score as the last line. `command.txt` holds `python evals/extract_invoice/score.py`. It sets the env var itself, so it works in PowerShell as well as bash.
- `check_grader.py`: 11 unit tests that spoil outputs on purpose. All pass.
- `evals/run_evals.py`: the skill's runner, copied unchanged.

**What the run showed**
- Core: 12 of 15 pass, score 0.80. One call cost $0.00035, so the whole run cost under a cent.
- C2 fails from the start, as the charter predicts. The invoice's currency `BTC` is accepted, because the code checks only three capital letters.
- C3 fails from the start, as predicted. A VAT invoice with the VAT outside the line items comes out `mismatch`.
- C6 fails on all three runs, which I did not expect. The invoice has no issue date, only a delivery date. The model uses the delivery date as the issue date. The charter says this must raise `InvoiceError` naming `issue_date`, so the case stays. It is a real failure of the seam.
- For 0.90 on the core set, 14 of 15 must pass. Fixing C2 and C3 in code alone gives 13, which is 0.87.

**Choices to check**
- The printed score is core-only while core is below 0.90. A full-set score needs the runner to run the extended cases below the target, which would record those runs as best results. I did not do that. Say if you want it.
- I copied only `run_evals.py`. `judge.py` and `calibrate.py` are not needed, since no grader is a model judge.
- I did not run a calibration, for the same reason.
- Spending: about $0.009 of the $2 budget, all on the probe and the one full core run. The $2 budget is recorded in `evals/spending.json`. The probe call is not in that file.
- Some Bash commands were denied in this session, so I used the file tools for reading the skill files and writing the project files.
- Nothing is committed, because the folder is not a git repository.