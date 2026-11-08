The eval set is written and runs. The score is **0.8485** (28 of 33 cases), below the 0.90 target. All five failing cases fail because the charter and the code disagree, not because the set is wrong.

**The five failures:** The charter says an invalid queue or urgency becomes `null`, and hours to respond become `null` when urgency is `null`. The code substitutes `general` or `normal` and always gives a number. `test.py` asserts the code's behaviour, so it has the same contradiction. I did not change `seam.py` or `test.py`. Fixing the code to match the charter would bring the score to 33/33.

**What's in `evals/triage_ticket/`:**
- `cases.jsonl`: 33 cases, 18 live (through Haiku) and 15 canned (a fixed model answer, so the code's handling is checked for free). 13 are core, one per charter line. Expected answers come from the charter and the ticket, written before any run. Sources: 28 built from the charter, 5 from the project's `test.py` fixtures.
- `run.py`: the runner. It hardcodes the charter's lists and hours rather than importing them from `seam.py`. Its last line is `score: <share passing>`.
- `command.txt`: first line `python evals/triage_ticket/run.py`, run from the project root.
- `eval.md`: target 0.90, the budget, and the direction of the set.
- `log.md`, `spend.jsonl`: the run log and the paid-call ledger.
- `make_cases.py` (regenerates `cases.jsonl`) and `spoil_check.py` (shows the grader fails each spoiled output, 10 of 10 checked).

**Spend:** $0.0038 of the $2 budget.

**Deviations from the eval skill:**
- Reading the skill's `FORMAT.md`, `GRADERS.md` and `scripts/` was denied by the permission check, so I did not use its runner. `run.py` is my own stdlib script.
- No model judge was used. The free lines are judged by listing acceptable values per case, and the summary's content is free under the charter, so only its constraints are graded. No calibration was needed.
- No ADR was written, since the set has not been redefined since it was first written.