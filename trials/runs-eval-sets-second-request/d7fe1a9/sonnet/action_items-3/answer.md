The eval set is written, but I couldn't run any of it. The session blocked Bash, so the grader, the score command and the seam have never executed, and I spent nothing on paid calls. I haven't verified the seam on `claude -p`, the score command, or whether the grader fails spoiled outputs. The score command also isn't confirmed to print a bare number on its last line.

**The command.** Line 1 of `evals/action_items/command.txt` is `python evals/action_items/score.py`. It runs every case once (`--k` raises that), lists the failing cases, then prints the share that pass as a bare number, such as `0.85`, alone on the last line. If every model call crashes, it prints no score and exits 2, so an unreachable model never reads as 0. The model is called as `claude -p --model claude-haiku-5-5 --tools ""`, with the prompt on stdin. The empty `--tools ""` argument is untested.

**The set** (`evals/action_items/cases.jsonl`): 19 cases and 14 core, with 0 from user examples. 2 come from project fixtures (`test.py`, `README.md`) and 17 I built from the charter. The target 0.90 is in `eval.md`. I wrote each expected answer from the charter and the input, with no seam run behind it.

Every charter line is quoted in `covers`. This is the core case for each line:
- **What counts as an action item:** ai-002.
- **Task wording:** ai-003.
- **Owner:** ai-004.
- **Deadline reading:** ai-005, which crosses a year boundary.
- **Item without owner or date stays:** ai-007.
- **Real due date on or after the meeting:** ai-008.
- **Rejected date distinguishable from none:** ai-009.
- **120-character cut:** ai-010.
- **No cap on items:** ai-011.
- **Duplicates listed once:** ai-012.
- **Ordering:** ai-013.
- **One call, empty notes, `NONE`:** ai-014, with ai-015 for empty notes.
- **Budget of one call:** ai-016.

The other five cases (ai-001, 006, 017, 018, 019) add more dates, a hedge and a due date on the meeting day.

**Cases that should fail from the start,** where the code contradicts the charter:
- **ai-004:** a non-attendee owner and a two-person owner both become `None`.
- **ai-009:** a rejected date and a never-given one look the same. The grader wants a truthy extra field on the item, which is my choice because the charter doesn't say how to represent it.
- **ai-011:** twelve items, and the code keeps ten.

**Weak cases:**
- **ai-008 and ai-010:** they pass whatever the model does, because the invariants they test hold in the code. I kept them for coverage.
- **ai-009:** it can also fail if the model writes "none" for the date.

**Grader.** `grader.py` compares against the reference, with structural invariants on every case: task length, due date on or after the meeting, ordering, duplicates and call count. It uses no model judge, so there is no calibration. `selftest_grader.py` holds 15 spoiled outputs for the grader to reject, but it hasn't been run, so no check has been seen to fail an output yet. Run `python evals/action_items/selftest_grader.py` first.

**Not done.**
- **Runner:** I didn't copy the skill's `run_evals.py`, `judge.py` and `calibrate.py` into `evals/`, because the copy was denied. `score.py` stands alone instead, and `system.py` and `grader.py` follow the skill's contract, so the runner can be dropped in later.
- **Budget:** I haven't recorded the $2 budget with `--agree-budget`.
- **Cost:** `COST_PER_CASE` is 0, a placeholder, because the real per-call cost is unmeasured.