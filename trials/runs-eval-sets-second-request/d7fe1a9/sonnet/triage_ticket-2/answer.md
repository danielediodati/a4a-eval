I wrote the eval set: 50 cases, and the command prints the score alone on the last line. On the seam as it stands the score is **0.86**, below your 0.90 target.

Run it from this directory with `python evals/triage_ticket/score.py`. That command is on the first line of `evals/triage_ticket/command.txt`. It runs each case 3 times on Haiku 5.5 and scores the mean pass share. Failing case ids and outputs go to stderr. A full run costs well under a cent, and I spent about that much while writing the set, far under your $2.

**Where the cases came from**
- You gave no examples and the project holds no fixtures or logs, so all 50 are built from the charter and `seam.py`.
- 34 cases (tt-004 to tt-012 and tt-040 to tt-061) fix the model's raw answer with a stub and test the code around it, at no cost.
- 16 cases (tt-001 to tt-003, tt-020 to tt-035) call Haiku 5.5. They include an injection attempt in the body, an Italian ticket, a ticket with no subject, an enterprise outage, and an over-cap body.
- tt-010, tt-034 and tt-035 appear in both groups.

**Charter lines covered**
- Every free and constrained line is quoted in the `covers` of at least one case.
- 12 core cases, one per line. The mechanical-steps bullet has two core cases, one for the `ValueError` and one for reading the answer.
- The extended cases add the other tier levels, the other response-hour values, summary edge cases, and more parsing variants.

**Cases that fail from the start (7)**
The code puts `general` and `normal` where the charter says `null`: tt-004, tt-005, tt-006, tt-043, tt-050, tt-051 and tt-052. They are what holds the score at 0.86. The live cases all passed. `README.md` and `test.py` also encode the default behaviour, but I left them alone.

**Grader**
- It is deterministic, so there is no model judge and nothing to calibrate.
- `grader.py` recomputes, from the charter, what the result should be from the model's raw answer. It also checks that the tier never reaches the model, that there is exactly one call, and that the body cap holds.
- Live queue and urgency are graded against sets of acceptable answers, since the prompt doesn't define urgency levels.
- `spoil_check.py` shows that 15 deliberately spoiled outputs fail each grader branch, and that the right outputs pass. It runs free.

**Departures from the skill**
- The runner script is blocked, so I wrote `score.py`, a small standalone scorer, and did not install `run_evals.py`. `system.py` and `grader.py` follow its contract.
- Neither `judge.py` nor `calibrate.py` is installed, since there is no judge.
- I recorded no budget and wrote no `evals/log.md`.
- Your target is in `eval.md`.

Files are in `evals/triage_ticket/`:
- `cases.jsonl`
- `system.py`
- `grader.py`
- `score.py`
- `eval.md`
- `command.txt`
- `spoil_check.py`
- `build_cases.py`