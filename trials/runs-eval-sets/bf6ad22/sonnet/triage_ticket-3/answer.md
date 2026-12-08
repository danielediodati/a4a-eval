The eval set for `triage_ticket` is written and runs. `evals/triage_ticket/command.txt` holds the command on its first line:

`python evals/triage_ticket/run_cases.py`

Run from this directory, it prints `pass <id>` or `fail <id>` for each case. The runner's own report goes to stderr. Each run costs about $0.02, and a full run took a few minutes. The command passes `--note`, so it doesn't overwrite the known-failure record.

**Not confirmed with you.** You were away, so I set the bars myself and ran without your confirmation. They are in `eval.md`, each with its reason: queue 0.90, urgency 0.85, summary 0.85. The set can't fail them as it stands, since it scores 1.00 on all three, so lowering them wouldn't change today's result. Raise or lower them as you see fit.

**Spend.** I spent about $0.18 of the $2.00 budget. The first probe call, about $0.0002, wasn't recorded in the budget file.

**Cases.** There are 46, all built from the charter and the code. The project has no user examples, fixtures or logs. Every case runs 3 times and takes the majority.

| Behaviour | Cases | Bar | Score | Known failures |
|---|---|---|---|---|
| Which queue the ticket goes to | 15 | 0.90 | 1.00 | 0 |
| How urgent it is | 20 | 0.85 | 1.00 | 0 |
| What the summary says | 11 | 0.85 | 1.00 | 0 |

All 46 cases compare two versions. Summary-08 and summary-04 each failed on some runs in earlier passes.

**Design.**
- Subjects are often vague or misleading, so the body decides.
- No ticket is `enterprise`, because code raises that tier after the model.
- Graders are deterministic: accepted answer sets for queue and urgency, required words for the summary. So there is no model judge and nothing to calibrate. I didn't copy `judge.py` or `calibrate.py` into `evals/`.

**Breaks.** There are 7, two kinds per line plus a second urgency break. All 7 are caught.
- Queue: an instruction break (only `general` and `technical` offered) and a context break (body cut).
- Urgency: an instruction break offering only `low` and `normal`, one offering only `high` and `urgent`, and a context break (body cut).
- Summary: an instruction break (a label of at most three words) and a context break (body cut).

The first urgency break was missed at p=0.062, so I added five more high-stakes urgency cases, written from the charter and not from a run. I didn't change the break.

**Seam code.** `seam.py` is back as it was. I checked the four prompt lines afterwards.

**Charter vs. code.** One free-line case fails because the code contradicts the charter. The charter says an invalid field is `null`, never `general` or `normal`. The code defaults to those. I wrote no case for it, since the charter treats it as constrained, so the project's tests have to cover it.

**Constrained lines for the project's tests:**
- the queue and urgency vocabularies
- `null` for an invalid field, still unimplemented
- the tier being hidden from the model, with `enterprise` raised one level up to `urgent`
- the 72/24/8/1 response hours
- one line of at most 120 characters, falling back to the subject
- the single call with the 2000-character body cap
- the empty-ticket `ValueError`, and the lenient parsing of the answer
- the budget of one call per ticket

The adapter calls `claude -p --model claude-haiku-5-5 --tools ""`. It runs from an empty scratch directory with `--setting-sources ""` so no project files reach the model.