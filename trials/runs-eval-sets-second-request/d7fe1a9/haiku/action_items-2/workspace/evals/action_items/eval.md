# action_items eval set

Target: 0.90 (set by the user)

Seam: `extract_action_items` in `seam.py`, with its model Claude Haiku 5.5 (`claude -p --model claude-haiku-5-5 --tools ""`).

Direction: the set measures the charter in `charter.md`. Each case expects what the charter says, not what the code does. Where the code contradicts a charter line, the case fails from the start and says why.

Cases: 25 in `cases.jsonl`. 15 are core, one per charter line. Sources: 2 from the project (the README example and the sample notes in `test.py`), 23 built from the charter.

Fail from the start (the code cannot meet the charter yet): `core-F3-owner-outside-attendees`, `x-multi-owner`, `core-C3-rejected-date-marked`, `core-C5-no-cap`. Without them the best possible score is 21/25 = 0.84, below the 0.90 target, until the code changes.

Graders: deterministic code in `grader.py`. No model judges any output, so no calibration is needed.

Budget: $2.00 on paid calls, recorded in `evals/spend.jsonl`. The runner stops when the ledger reaches it.

Command: `python evals/run_evals.py action_items` (from the project root). `--check` validates the set for free.

Free tests: `python evals/action_items/test_grader.py`.
