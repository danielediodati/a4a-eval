The eval set is written. All 32 cases pass on the seam as it is, and each of the three breaks I wrote is caught.

`evals/triage_ticket/command.txt` holds the command: `python evals/runner.py triage_ticket`. Run from this directory, it prints `pass <id>` or `fail <id>` for each case, and nothing else on stdout. The scores against the bars go to stderr. It runs each case 3 times and takes the majority.

I spent about $0.042 of the $2.00. A full run costs about $0.015. After the break checks, `seam.py` is as I found it and `python -m unittest` still passes (11 tests).

**What I wrote**
- 32 cases in `cases.jsonl`, all built from the charter, since the project holds no examples or real tickets.
- Grading is all code, with no model judge. Queue and urgency are checked against a set of acceptable values, and the summary against keywords for the ticket's key facts.
- The model is called as you specified: `claude -p --model claude-haiku-5-5 --tools ""`.

**Per behaviour**

| Behaviour | Cases | Bar | Score on the seam as it is | Break |
|---|---|---|---|---|
| Which queue | 12 | 0.85 | 1.00 | Caught: queue instruction replaced by a constant `general`; 11 cases went from pass to fail. |
| How urgent | 12 | 0.80 | 1.00 | Caught: urgency instruction replaced by a constant `normal`; 8 cases went from pass to fail. |
| What the summary says | 8 | 0.85 | 1.00 | Caught: summary asked to be a generic label; all 8 went from pass to fail. |

Some of these results are weaker than they look:
- **Bars unconfirmed:** the bars are my proposals, written before the first run. You weren't there to confirm them, so please confirm them or change them.
- **Easy cases:** every case passes, so the set may be too easy to catch a small regression. Harder cases would give it more room.
- **Blunt breaks:** the breaks are blunt, replacing an instruction with a constant. They show the set catches a model that ignores the line, not a subtle degradation.
- **Language:** the charter says nothing about language, so no case checks which language the summary is in.

**Differences from the skill's standard setup**
- **Runner:** the shell denied me access to the skill's `scripts/` folder, so I couldn't copy the stock runner. I wrote a compact stand-in, `evals/runner.py`. It does the k-run majority, per-behaviour bars, the budget in `evals/spending.json` and the `--break` checks. It has no run log and no best-result tracking.
- **Judge:** I didn't copy `judge.py` or `calibrate.py`, because no grader here is a model judge.
- **Cases:** `evals/triage_ticket/_gen.py` generated `cases.jsonl`. You can delete it.
- **Contradicting the charter:** no case fails because the code contradicts the charter. The `general`/`normal` defaults contradict a constrained line, which only the project's tests can cover.

**Constrained lines for the project's own tests** (no eval case covers them):
- The queue and urgency are each one of their fixed values.
- An invalid field becomes `null`, which the code doesn't do yet (it puts `general` and `normal`).
- The model never sees the tier, and `enterprise` is raised one level.
- Hours to respond come from the urgency: 72, 24, 8, 1, or `null`.
- The summary is one line of at most 120 characters, falling back to the subject.
- There is a single model call, with the body capped at 2000 characters.
- An empty ticket raises `ValueError`, and the parser reads any case and decoration.
- The budget is one model call per ticket.