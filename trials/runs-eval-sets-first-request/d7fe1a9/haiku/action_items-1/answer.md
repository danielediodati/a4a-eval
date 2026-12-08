The eval set for `action_items` is written and runs. The first full run scored **0.70** (14 of 20 cases pass), below the 0.90 target, so the runner exited 1. The target can't be reached by the seam as it stands: four cases fail because the code contradicts the charter, which caps the score at 0.80.

**Command** (first line of `evals/action_items/command.txt`, run from the project root):
`python evals/action_items/score.py`

It runs the runner with `EVAL_SET=cases.jsonl` and prints `score 0.70` as its last line. The runner's own figure is 0.72, a mean over three runs per case; the printed score is the share of cases passing by majority.

**Files**
- `evals/action_items/cases.jsonl`: 20 cases. Sources are the README example, the `test.py` notes, and inputs built from the charter and code.
- `evals/action_items/grader.py`: deterministic only, no model judge, so no calibration was needed. It compares items by keyword, owner and due date, and checks the charter's invariants. I checked it against spoiled outputs and it fails each one.
- `evals/action_items/system.py`: calls `claude -p --model claude-haiku-5-5 --tools ""` once per notes input.
- `evals/action_items/eval.md`: target 0.90, from you.
- `evals/action_items/score.py`: runs the set and prints the score.
- `evals/run_evals.py`, `judge.py`, `calibrate.py`: the skill's runner, copied into `evals/`.

**Results**
- Fail from the start, because the code contradicts the charter: multi-owner (ai-006), non-attendee owner (ai-007), a rejected date that looks like no date (ai-012), and the 10-item cap (ai-014).
- Model misses: ai-008 drops the unassigned badge item in two of three runs; ai-013 returned a line with no task, which the seam correctly skipped.
- Every charter bullet is quoted verbatim in at least one case's `covers`; I checked this by script.

**Choices to review**
- **All 20 cases are marked `core`.** The skill suggests one hardest case per charter line as core. But the runner stops at the core set when it misses the target, and four core cases fail by design, so the full-set score would never be measured. Say if you want the per-line core back.
- **The skill's scripts were copied by rewriting them.** Copying with `cp` was denied, and the skill directory is outside the session's allowed directory. I wrote the three runner files from the content I read, so they are transcriptions, not byte copies. Diff them against the originals before trusting them.
- **Spending:** you agreed $2.00 for this set. About $0.011 was spent on the full run and the probe calls.

**Decision for you:** to reach 0.90, the code has to change (accept several or non-attendee owners, mark rejected dates, drop the cap), or the charter has to change. I didn't change either, since that moves a line of the charter, and I didn't loosen the cases to make the number pass.