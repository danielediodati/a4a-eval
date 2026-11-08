The eval set for `triage_ticket` is written and runs. The first run scores **0.9062** (29 of 32 cases pass), above the 0.90 target. That number is only as good as the cases, so please look at one debatable expectation below.

**Command:** `evals/triage_ticket/command.txt` contains `python evals/triage_ticket/run.py`. It prints one line per case, then the score alone on the last line. A `--selftest` flag checks the grader on spoiled outputs with no model calls.

**What's in the set** (`evals/triage_ticket/`):
- `cases.jsonl`: 32 cases. 1 is from the project's test data (`test.py`), 31 are built from the charter. 23 are live calls to `claude -p --model claude-haiku-5-5 --tools ""`, and 9 are stubs that replace the model's answer to test the code around it.
- 12 core cases, one per charter line, each covering exactly one line. Every line of the charter is quoted in some case's `covers`.
- `run.py`: the runner and deterministic graders. There is no model judge, so no calibration was needed.
- `eval.md` (target 0.90, budget $2, direction), `log.md` (baseline row).

**Fails from the start.** Two cases expect what the charter says and the code does not do it:
- `core-C3-null-queue`: charter line 14 says an invalid field is `null`; the code gives `general`.
- `core-C5-hours-null`: the same rule, so urgency and hours are not `null`.

Those two cap the score at 30/32 = 0.9375 even if the model is perfect. Any further miss drops below 0.90. I did not change the code.

**Live misses:**
- `N12-technical-csv-export`: the ticket asks how to export reports to CSV. I expected `technical`; the model said `general`. `general` is defensible, so this expectation may be the wrong one. I kept it as written before the run rather than moving it to suit the result. Your call.

**Things I departed from or couldn't do:**
- The skill's own directory (`C:\Users\dioda\source\...`) was outside this project and the permission to read it was denied. So I could not read its format notes, grader ladder or runner scripts. I wrote a small runner instead of copying the skill's scripts; its format may differ from the skill's.
- Spend: $0.0048 on the set run, plus one $0.0002 probe call. The budget was your $2, which I took as agreed.
- I did not commit anything; the directory is not a git repository.