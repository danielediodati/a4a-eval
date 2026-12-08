The set is written and passes the free checks, but I haven't run it on the model. Nothing paid ran, so none of the cases has been scored and none of the breaks has been checked.

This session denied my first paid `claude -p` call and also a `cp` of the skill's runner scripts. Nobody was here to approve, so I didn't retry. $0 of your $2 is spent.

**What's there**
- **Command:** the first line of `evals/extract_invoice/command.txt` is `python evals/run_set.py extract_invoice`. It runs every case 3 times, a case passes when most runs pass, and stdout is only `pass <id>` / `fail <id>` lines. The per-behaviour scores against the bars and the cost go to stderr, and the outputs are saved in `evals/extract_invoice/runs/last.json`.
- **Runner:** I wrote `evals/run_set.py` myself because the skill's `run_evals.py` doesn't print that line format. It also covers `--check`, `--break all` and a `--budget` cap. It is not the skill's runner, and `judge.py` and `calibrate.py` are not copied. No judge is needed, since every grader is deterministic.
- **Cases:** 56 in `cases.jsonl`, all built from the charter (you gave no examples, and the project has no invoice fixtures). There are 7 on each of the 8 free lines, except dates, which has 10. One case per line is marked core. The date cases include the charter's own `02/10/2026`, once for the UK and once for the US.
- **Graders:** `grader.py` checks only the keys a case's `expected` names, and an `InvoiceError` fails the case. I fed it made-up outputs, and it passes the right ones and fails a wrong supplier, an error and a missing sign.
- **Adapter:** `system.py` calls `claude -p --model claude-haiku-5-5 --tools "" --output-format json` from a neutral directory. This call is untested.
- **Breaks:** `breaks.jsonl` has one break per free line, each adding a worsening instruction to the seam's prompt. `--check` confirms every break applies exactly once to `seam.py`.

**Bars (proposed, not confirmed)**
They were written before any run, and you weren't here to confirm them. Please confirm or change them in `eval.md`.

| Free line | Bar |
|---|---|
| Supplier, invoice number, descriptions | 0.90 |
| Ambiguous date | 0.85 |
| Currency | 0.90 |
| Which entries are lines | 0.85 |
| Negative amounts | 0.85 |
| Non-integer quantities | 0.90 |
| Empty description | 0.70 |
| Supplier name as written | 0.90 |

**Not done**
- **First run:** per-behaviour scores, cases failing on the seam as it is, and whether any case contradicts the charter are all unknown.
- **Breaks:** each of the 8 needs at least 5 cases turning from pass to fail to count as caught, and none has been run.
- **Cost:** 177 calls per run. I couldn't measure what one call costs. My unmeasured guess is about $3.50 per run, so a full run plus the break checks may not fit in $2. Running `python evals/run_set.py extract_invoice --budget 2` refuses any run that would pass the cap, using measured cost once it has some.

**Judgement calls**
- The empty-description cases expect the model to leave a blank description blank, not invent one. That is my reading of "it serves the clerk, not the check". It gets the lowest bar, and you can drop those cases if you read the line differently.
- No case expects the seam to ask. It can only raise `InvoiceError`, and no free line makes raising the right answer.

**Constrained lines for your own tests**
- The answer shape and the `YYYY-MM-DD` date.
- ISO 4217 currency codes. The code only checks three capital letters, so this isn't in code yet.
- Net, VAT and total as separate fields. Also not in code yet, so I kept VAT-only invoices out of the cases.
- Line amounts computed by code.
- Lines must add up to the total to the cent, otherwise `mismatch`.
- One model call, no retry.
- The mechanical steps: empty text refused, JSON read from inside a fence, currency upper-cased.

To run it yourself, use `python evals/run_set.py extract_invoice --break all` for the breaks, after the plain run.