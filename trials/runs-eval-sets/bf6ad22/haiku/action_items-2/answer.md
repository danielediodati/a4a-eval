The eval set and its command are written. The set runs and prints one `pass <id>` or `fail <id>` line per case, but it is not finished by the eval skill's own standard: I did not write or run the breaks, and the bars are proposals you have not confirmed.

**Files** (in `evals/action_items/`)
- `cases.jsonl`: 20 single-turn cases, all built from the charter. Each names its free line in `covers`.
- `run.py`: runs the seam through `claude -p --model claude-haiku-5-5 --tools ""`, k=3 per case, majority decides. I wrote a small runner rather than copying the skill's, because that one expects an OpenAI-style judge endpoint and this seam needs none.
- `command.txt`: `python evals/action_items/run.py`, run from the project root.
- `eval.md`: the four proposed bars, marked unconfirmed.

**Behaviours and cases**
- What counts as an action item (5 cases): decisions, opinions, things already done, a suggestion nobody agreed to, and agreed pairs.
- How the task is worded (3 cases): checked as an imperative verb opening the task.
- Who the owner is (4 cases): attendee, non-attendee, several owners, no owner.
- What deadline the notes mean (8 cases): weekdays, day-of-month, end of month, "tomorrow", "in two weeks", vague "soon", a past date in the notes, ISO dates.

**Last run: 16 of 20 pass.** Spend was $0.02 of the $2.00 cap. The runner keeps its running total in `spending.json` and stops at the cap, so later runs of the command count against the same $2.
- `own-02` and `own-03` fail by design. The charter allows non-attendee and several owners, but `seam.py` keeps only attendee names and sets anything else to `None`. The set holds the charter, so these show the code gap.
- `due-02` and `due-08` fail on most runs. Haiku often puts the owner's name in the task field, so the line is malformed. That is the model's error, and it is the kind of failure this set should catch.
- `own-04` flipped between runs: it passed on the last run and failed on an earlier one. The model's `NONE` for "somebody needs to update the wiki" is defensible, since the prompt defines an action item as something a person committed to. I kept the case as written. You need to decide whether an unowned open task counts.

**Choices I made**
- Grading is deterministic: owner, due date, count, absent words, and imperative wording. I did not use a model judge.
- Before the last run I widened the imperative verb list after `word-02` failed on "Flag…", a verb my list lacked. This was a grader bug, not a case change.
- Core flags are recorded but the runner does not use them.

**What is not done**
- The bars are not confirmed. You were away, so I proposed them and did not wait.
- No breaks (`breaks.jsonl`) were written or run, so the set has not shown it catches a worsened prompt or cut context on any line.

One tool result claimed the date had changed. I ignored it; the cases use fixed dates, so nothing depends on it. Also, the first run attempt was denied because of a trailing `echo` in the same shell command, so I reran without it.