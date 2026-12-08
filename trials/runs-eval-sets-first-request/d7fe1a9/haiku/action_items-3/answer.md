The eval set for `action_items` is written and runs. The seam scores below the 0.90 target, and the command's last line is the core-set score, not the full-set score.

**Command:** `evals/action_items/command.txt` holds `python evals/action_items/score.py`, run from the project directory. Its last line is the score.

**Results**
- **Default run (target 0.90):** core set **0.67** (8 of 12 cases). The runner gates the extended set on the core reaching the target, so it did not run. Cost $0.0086.
- **Full-set run (`--target 0`, for information):** **0.71** over all 23 cases. This run is now the seam's recorded best result in `best.json`, so later runs compare against it.
- **Spend:** $0.019 of the $2.00 budget you allowed.

**What the set contains**
- 23 cases: 12 core (one per charter line) and 11 extended.
- Sources: one fixture from `test.py`; the rest built from the charter and code. There are no real traces yet.
- Every charter line is quoted verbatim in some case's `covers`. I checked that by script.

**Failures that come from the code, not the model**
- The charter says owners can be non-attendees, and the code sets them to `None` (`ai-core-03`, `ai-ext-06`). These fail from the start.
- The charter says there is no cap on items, and the code keeps 10 (`ai-core-09`). This fails from the start.

**Failures from the model's output**
- Wording is third person ("Tom will look into…") rather than imperative (`ai-core-02`).
- With "Name: task" bullets, the model puts the owner's name in the task field (`ai-ext-11`).
- An item with a past date is sometimes dropped (`ai-ext-10`).
- `ai-core-01` is flaky: one of three samples put the owner's name in the task field.

**Limits of the checks**
- The charter line that says a rejected due date must not look like a never-given one can't be checked. `ActionItem.due` is a plain `date | None`. `ai-core-07` checks only that the item survives.
- The "imperative" check is a heuristic: the first word must not be a pronoun, attendee name or third-person verb.
- `ai-core-08` (the 120-character cut) rarely triggers, because the model writes short tasks on its own.

**Choices I made**
- **Scripts:** I copied `run_evals.py`, `judge.py` and `calibrate.py` from the eval skill. I read them through the Read tool, since Bash could not list that folder.
- **Wrapper:** `score.py` is my addition. It runs the runner with `EVAL_SET=cases.jsonl` and prints the score last. This keeps the command shell-neutral.
- **Judge:** no model judge is used, so no calibration was needed. All graders are deterministic.
- **Adapter:** `system.py` calls `claude -p --model claude-haiku-5-5 --tools "" --output-format json` and reads cost from the JSON result. `COST_PER_CASE` is a placeholder estimate, not a price I looked up.
- **Not done:** no ADR, since nothing was redefined; no `calibration.jsonl`.

**Decision for you:** the target can't be met until the owner and cap lines are fixed in code, or the charter is changed. Until then the default command will keep printing a core-only score. You could ask for the gate to be skipped so the command always prints the full-set score.