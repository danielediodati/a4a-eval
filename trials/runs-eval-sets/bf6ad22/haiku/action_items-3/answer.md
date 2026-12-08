The eval set is written and its command works, but the set is not finished. Most of its breaks are not caught yet, and the bars are unconfirmed.

**Files** (all in `evals/action_items/`)
- `cases.jsonl`: 32 cases over the four free lines of `charter.md`. Each case names the free line it checks in `covers`.
- `eval.md`: four bars at 0.80, one per free line. I proposed them before the first run. You have not confirmed them.
- `breaks.jsonl`: an instruction break and a context break per free line, 8 in all.
- `run.py`: runs the set on `seam.py` through `claude -p --model claude-haiku-5-5 --tools ""`, three runs per case, majority vote.
- `command.txt`: `python evals/action_items/run.py`. It prints `pass <id>` or `fail <id>` per case, then a per-behaviour summary on stderr.

**Deviations from the skill**
- I could not copy the skill's runner. The copy and the directory listing were both denied, so I wrote a smaller runner. It has no known-failure bookkeeping, no `best.json` or log, and no persona support. It caps spending at $2 in code.
- The budget is $2. About $0.08 has been spent so far.
- I added 6 cases after the first run, to reach the minimum for each break: four wording cases and two deadline cases. They come from the charter, not from the failures.

**Results on the seam as it is**

| Behaviour | Score | Bar |
|---|---|---|
| What counts as an action item | 0.83 | 0.80 |
| How the task is worded | 0.40 | 0.80 |
| Who the owner is | 0.62 | 0.80 |
| What deadline the notes mean | 0.88 | 0.80 |

Of the failing cases:
- **Real misses by Haiku:** it keeps "Priya will…" as the task (`wd-owner-name`, `wd-plain-action`, `wd-no-subject`). It writes long tasks (`wd-long-winded`). It dates "by the 20th" to November (`dl-the-20th`). It drops "The finance team will reconcile…" (`wd-team-subject`).
- **The code contradicts the charter:** `ow-non-attendee` and `ow-outside-vendor` fail because the seam sets owners outside the attendee list to `None`. The charter allows them.
- **Questionable cases, kept failing as written:**
  - `wc-unassigned` and `wd-passive` describe needs with no committed person, which the charter does not count as action items.
  - `ow-several`: the seam split "Ana and Priya will both review the budget" into two items, one per owner. My grader wants one item with both names. That split may be a valid reading.

**Breaks: 1 of 8 caught**
- Caught: `dl-instruction`.
- Missed: `wc-instruction` (0 of 5 stable cases turned to fail), `wc-context` (3 of 5), `ow-instruction` (1 of 5), `dl-context` (4 of 5; the sign test needs 5).
- Short of cases (fewer than 5 cases pass on every run): `wd-instruction`, `wd-context`, `ow-context`.

The instruction breaks are missed because Haiku often follows the charter without the instruction. Catching them needs cases where the instruction decides the answer.

**Still to do**
- Confirm the four bars.
- Add stable cases for the wording and owner lines, and cases where each instruction decides the answer, then rerun `--breaks`.
- Decide on the questionable cases above.

`seam.py` is back to its original bytes, and no break guard is left behind. The break check exited with code 1 because of the missed and short breaks.