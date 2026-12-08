The eval set is written, but it isn't finished: three of the eight breaks aren't caught. The command runs and prints `pass <id>` or `fail <id>` for each case. It is the first line of `evals/action_items/command.txt`:

`python evals/action_items/run_cases.py`

I spent about $0.35 of the $2 budget. `seam.py` is as I found it.

**What's there**
- **Files:** everything is in `evals/` (the runner scripts, plus `cases.jsonl`, `system.py`, `grader.py`, `eval.md` and `breaks.jsonl` under `action_items/`). `system.py` calls the real seam through `claude -p --model claude-haiku-5-5 --tools ""`.
- **Cases:** 58 cases, all built from the charter, since you gave no examples and the project holds no fixtures. The grader is deterministic: keywords, exact owners and dates, and a first-word verb check for wording. There is no model judge, so nothing needed calibrating.
- **Bars:** I set them myself because you were away, so they are not confirmed by you. I fixed them before the first run.

**Per behaviour, on the seam as it is** (one full run; known failures are not recorded in `known.json`, whose last run left it empty):

| Behaviour | Bar | Score | Cases | Instruction break | Context break |
|---|---|---|---|---|---|
| What counts as an action item | 0.85 | 1.00 | 15 | missed | caught |
| Task wording (short imperative) | 0.80 | 0.46, below its bar | 13 | missed | caught |
| Who the owner is | 0.85 | 0.78, below its bar | 18 | missed | caught |
| What deadline the notes mean | 0.85 | 1.00 | 12 | caught | caught |

- **Wording:** the seam really does produce clumsy tasks: "Tom to check…", noun phrases like "Finance sign-off…", and tasks cut at 120 characters. I did not loosen the cases.
- **Owner:** five cases (`owner-01`, `-02`, `-06`, `-08`, and `-03` or `-09` on some runs) fail because the code contradicts the charter. The code keeps only attendees' names and sets any other owner to `None`, so "Marta Olsen from legal" and "Ana and Tom" come out as no owner.
- **Case corrections:** before the final run I fixed two cases of mine (`items-05`, `items-07`) whose absent-keyword check matched the correct answer. I also added verb-start checking to the wording grader after a break showed it passed noun-phrase tasks.

**Why it isn't finished:** the instruction breaks for the first, second and third behaviours are missed. Haiku keeps answering correctly when the prompt is weakened. Extra cases for each (16 of the 58) didn't change that. I did not make the breaks cruder, and I did not recheck the instruction break for the deadline line after the last grader change. The context breaks were caught in the earlier run, before I added cases and the verb check, and I haven't re-run them since.

**Not in this set, for the project's own tests:**
- an item without an owner or date stays in the list
- the due date is a real date on or after the meeting
- a rejected due date must not look like one never given (code sets both to `None`)
- tasks over 120 characters are cut at a word with an ellipsis
- no cap on the number of items (code keeps 10)
- the same task and owner is listed once
- dated items sort first, soonest first
- one model call, no retry, empty notes, `NONE`, malformed lines
- the budget of one call per set of notes

**Running it again:** the runner enforces the $2 budget in `evals/spending.json`, with about $1.65 left. A full run costs about $0.05. A break check costs about $0.02. For more than that, re-agree a budget with `python evals/run_evals.py --agree-budget <dollars> --note "action_items eval set"`.