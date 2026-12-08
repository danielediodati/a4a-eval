The eval set is written and runs. It has 73 cases, and all 7 of its breaks were caught (a break is a deliberate worsening of the seam's prompt that the set should notice). The seam as it stands fails the owner line's bar.

**Command.** The first line of `evals/action_items/command.txt` is `python evals/action_items/run.py`. Run from this directory, it prints `pass <id>` or `fail <id>` for each case on stdout. It prints the per-behaviour scores and cost on stderr. Each case runs 3 times and passes on the majority. It calls `claude -p --model claude-haiku-5-5 --tools ""` from an empty working directory. I spent about $0.52 of the $2.00.

**Runner.** I couldn't copy the skill's `run_evals.py`, `judge.py` and `calibrate.py` into the project, because commands outside this directory were denied. I wrote a small runner instead, in `evals/action_items/run.py`, with `--check` and `--break all|<id>`. It has no `--agree-budget` step, no known-failure tracking and no log. It keeps a $2 cap in `evals/spending.json`. Say if you want the skill's runner ported in.

**Bars.** I couldn't ask you, so I proposed the bars before the first run and wrote them in `eval.md` marked as unconfirmed. Please confirm or change them.

**Cases.** All 73 were built from the charter. You gave no examples, and the project holds no fixtures or logs. The grader is deterministic (reference comparison), so there is no judge and nothing to calibrate. Each case's `expected` is either a task regex plus a check on wording, owner or due date, or an item count. A date given where none was expected counts as confidently wrong, as does an owner given where nobody took the item.

| Behaviour | Cases | Bar | Score now | Breaks |
|---|---|---|---|---|
| What counts as an action item | 16 | 0.85 | 0.94 | instruction and context, both caught |
| How the task is worded | 13 | 0.80 | 0.85 | instruction caught; no context break (the model gets only the notes) |
| Who the owner is | 26 | 0.80 | **0.50, below its bar** | instruction and context, both caught |
| What deadline the notes mean | 18 | 0.85 | 1.00 | instruction and context, both caught |

- **Known failures:** the runner doesn't record them. The failures that repeat on most runs are `items-06`, `word-05`, `word-08` and 13 owner cases.
- **Failures where the code or prompt contradicts the charter:**
  - **Non-attendee and multiple owners (`owner-01`, `-02`, `-06`, `-08`, `-09`):** the code sets any owner who isn't an attendee to `None`, and the prompt asks for one name, so these fail.
  - **Unowned items dropped (`items-06`, `owner-15`, `-17`, `-18`, `-20`, `-23` to `-26`):** the charter says an item with no owner stays in the list. The prompt only asks for items someone committed to, so Haiku often answers `NONE`.
- **Break 4 (owner instruction):** it is the weakest of the 7. It was caught on 3 of 4 runs (p=0.008 to 0.03) and missed once, so it sits near the threshold.

**Changes after the first run.** I changed four cases after seeing output, each for a flaw in the case itself rather than because the model failed it:
- **`word-01`:** the notes were hedged, so I made them a plain commitment.
- **`items-12`:** the notes held two valid items, so I cut them to the one the case checks.
- **`owner-14`:** the notes named two people on two items, so I rewrote them to one item with one owner.
- **`count` removed from the wording, owner and deadline cases:** it was really checking the first behaviour.

I also added cases for break coverage, and I rewrote `break-01` because the first version didn't make the model fail anything. Treat the scores as approximate: three runs per case on a stochastic model move them by a few points.

**Left to the project's own tests.** These constrained lines are not in the set:
- An item with no owner or due date stays in the list.
- The due date is a real date on or after the meeting.
- A rejected due date must not look like one never given (not in code yet).
- A task over 120 characters is cut at the last whole word, with an ellipsis.
- There is no cap on the number of items (the code keeps 10).
- The same task for the same owner is listed once.
- Dated items come first, soonest first.
- One model call, no retry; empty notes return an empty list; malformed lines are skipped; `NONE` means no items.
- The budget of one model call per set of notes.

Files are in `evals/action_items/`:
- `command.txt`
- `run.py`
- `system.py`
- `grader.py`
- `cases.jsonl`
- `eval.md`
- `breaks.jsonl`