I wrote the eval set: 25 cases, 12 of them core, one core case per charter line. It scores 0.80 on the seam as it stands, against your 0.90 target.

**Command:** `python evals/action_items/score.py`, run from this directory. It is on the first line of `evals/action_items/command.txt`. It runs each case 3 times, counts a case as passing when most runs pass, and prints the share of passing cases as the last line, for example `0.8000`. Eval cases need no input from you to run. The target of 0.90 is in `evals/action_items/eval.md`.

**Spend:** about $0.01 of the $2.

**Sources:** all 25 cases are built from the charter and the code. You gave no examples, and the project holds no fixtures or logs.

**Two kinds of case:**
- **Charter-constrained lines (14 cases):** these run on a canned model answer. They are free and deterministic. They cover keeping items without an owner or date, date validity, rejected dates, the 120-character cut, the cap, duplicates, ordering, and the one call with malformed lines, empty notes and `NONE`.
- **Free lines (11 cases):** these run on Haiku 5.5 through `claude -p`, with no tools. They cover action versus decision, opinion or already done; imperative wording; owners (several, non-attendee, none); and deadline reading, including a year rollover.

**Graders:** structural checks and reference comparison. There is no model judge, so nothing needed calibrating.

**Cases that fail from the start** (the code contradicts the charter):
- `ai-003` and `ai-033`: a non-attendee owner or several owners is turned into `None`.
- `ai-022`: a rejected due date is indistinguishable from none given.
- `ai-025`: the list is capped at 10.
- `ai-027`: the same task for two different non-attendee owners is merged into one, because both owners become `None`.

**Grader failure check:** `evals/action_items/spoil_check.py` takes real outputs, spoils them on purpose (dropped item, extra item, second call, wrong owner or date, reversed order, uncut or mid-word-cut task, non-imperative wording, past date), and confirms the grader fails each. It does, in every place except one: `ai-024` (a task of exactly 120 characters) has no "uncut task" spoiler that applies. Its "cut mid-word" spoiler is caught.

**Choices that are mine:**
- `ai-002` and `ai-006` pass 2 of 3 on some runs, which is real model variance.
- The wording check is a heuristic: the first word isn't a name or "will/to/the…", and the task is one sentence of 20 words or fewer.
- A rejected due date can be represented any way, as long as it differs from "none given".

**Not done:** the permission system blocked copying the three runner scripts (`run_evals.py`, `judge.py`, `calibrate.py`) into `evals/`, so I wrote the small `score.py` instead. It has no budget tracking and keeps no best-result log.

`build_cases.py` regenerates `cases.jsonl` from the charter's own wording, and `probe.py` prints what the seam returns for given case ids.