The eval set is written and the command works, but the set is not finished. Three of the six breaks are missed, and the bars are my proposals, not yours.

**What's there** (`evals/action_items/`, with `run_evals.py`, `judge.py`, `calibrate.py` copied into `evals/`)
- `cases.jsonl`: 60 cases, all built from the charter (your examples are the seeds). Behaviour A (what counts as an item) 18, B (wording) 13, C (owner) 20, D (deadline) 9. Four are core.
- `grader.py`: deterministic checks only. No model judge, so no calibration. The wording check is a heuristic (base-form opener, no modal, third-person or past form), so it is a proxy.
- `system.py`: runs the seam with `claude -p --model claude-haiku-5-5 --tools ""` from a temp directory.
- `eval.md`: bars A 0.85, B 0.80, C 0.85, D 0.80. I proposed these with reasons and you were not there to confirm them.
- `breaks.jsonl`: an instruction and a context break per line. A and B have a `none` context record, because the notes are the input every line reads.
- `command.txt`: `EVAL_SET=cases.jsonl python evals/run_evals.py action_items --all --workers 4 --cases | grep -E "^(pass|fail|known) " | sed "s/^known /fail /"`. I ran it and it printed 60 lines. It takes about 8 minutes and costs about $0.03.

**Last full run** (by majority of three runs)
- A 18/18: 1.00, passes.
- B 12/13: 0.92, passes. `task-05` fails on every run.
- C 16/20: 0.80, below the 0.85 bar. `owner-04` and `owner-09` fail because the code drops non-attendee owners, which is what the charter says to expect. `owner-03` and `owner-10` fail because the model splits a several-owner item into two items; the charter allows one item with several owners, so I count it as a failure, though it is arguable.
- D 8/9: 0.89, passes. `due-08` fails.

**Breaks: 3 of 6 caught.** Caught: owner-context (7 flips), deadline-instruction (7), deadline-context (6). Missed: item-instruction (1 flip), owner-instruction (1 flip), wording-instruction (0 flips, measured on the 50-case set). Haiku still follows the definition sentence and still uses the attendee list, so removing the exclusion sentence or the "as written in the list" phrase changes little. Five added decision-in-imperative cases and five surname or title cases did not flip. I did not make the breaks cruder to catch them.

**Things you should know**
- The command prints `fail` for known failures, and a known failure is taken from the previous run's list. So a case can print `fail` although it passed every run in the current run: `owner-02`, `item-13`, `item-14`, `item-18` and `task-03` did in the last run.
- `item-14`'s check (absent "book") also matches "booking", which is a legitimate confirmation. It is probably too broad. I did not change it, because a case change would need that line's breaks re-run.
- Two cases were corrected after the first run. `item-02` checked for "launch", which a correct item can contain, so it now checks "move". `task-04` had no commitment in its notes, so it now has "I'll get the caterer's menu". No bar was changed.
- Constrained lines, which the project's tests must cover, are not in the set. Two contradict the code: the cap (charter says none, code keeps 10) and a rejected due date (charter says it must not look like none, code sets None).
- Two commands were denied by the harness, a re-run of `--all` with a shell variable and a `git` check. I did not retry them. I confirmed `seam.py` is back to its original text after the break runs.
- Spending: about $0.27 of the $2.00 you approved.

**Decisions for you**
1. Confirm or change the bars in `eval.md`.
2. Accept the three missed instruction breaks, or name a different break for each.
3. Fix `item-14`'s check, then re-run that line's breaks.