The eval set is written: 51 cases, and the command prints `pass <id>` or `fail <id>` for each. I spent $0.20 of the $2.00 budget.

The command is `python evals/action_items/run_cases.py`, on the first line of `evals/action_items/command.txt`. Its stdout is only the case lines; the runner's report goes to stderr. The wrapper calls `evals/run_evals.py --all`, so each run is logged and counts against the budget. After $2 of spending, the wrapper will fail until a new budget is agreed with `--agree-budget`. A case passes when it passes on the majority of its 3 runs.

**Bars are unconfirmed.** You weren't there to confirm them, so I proposed them and set them in `evals/action_items/eval.md` before the first run. Please check them. The reasons are in the file.

**Cases.** 2 come from your own files (the README example and the `test.py` fixture). The other 49 I built from the charter. No traces or logs exist. The grader is deterministic and uses no model judge, so there is nothing to calibrate. I read the failing cases against their inputs and corrected none of them.

| Behaviour | Bar | Score now | Cases | Break |
|---|---|---|---|---|
| What counts as an action item | 0.85 | 1.00 | 17 | caught (16 turned to fail, p<0.001) |
| How the task is worded | 0.80 | 0.56 | 9 | caught (5 turned, p=0.03) |
| Who the owner is | 0.85 | 0.58 | 12 | caught (6 turned, p=0.02) |
| What deadline the notes mean | 0.85 | 1.00 | 13 | caught (9 turned, p=0.002) |

Overall score on the seam as it is: 0.80. The wording and owner behaviours are below their bars.

- **The first break of "what counts" was missed.** It only turned 2 cases, so I added 7 harder cases on that line. Even then the model ignored the weak break, so I made it stronger: it now asks for every follow-up point, decisions, opinions and finished jobs included. The first three breaks were caught on the first pass.
- **Cases that fail because the code contradicts the charter.** The charter lets the owner be a non-attendee or several people, but the code sets any such owner to `None`.
  - ai-022: owner is two attendees.
  - ai-023: owner is an outsider from legal.
  - ai-024: owner is an outsider team, Halden's procurement.
  - ai-030: owner is an attendee and an outsider.
  - ai-031: owner is a client.
- **Real model failures.** Haiku wrote tasks over 12 words in ai-012, ai-017 and ai-018. ai-011 failed in the final run but passed in the first, so it is noisy.

The project's own tests must cover these lines of the charter, because code holds them and they aren't part of the set:
- An item without an owner or due date stays in the list.
- The due date is a real date on or after the meeting.
- A rejected due date must not look like one never given. The code currently sets both to `None`.
- A task over 120 characters is cut at the last whole word with an ellipsis.
- No cap on items. The code keeps 10.
- Duplicates are listed once.
- Dated items come first, soonest first.
- One model call, no retry. Empty notes skip the call. Lines not in `task | owner | due` form are skipped. `NONE` means no items.
- The budget: one model call per set of notes.

`seam.py` is as I found it; the break edits only applied during the checks. The runs are saved under `evals/action_items/runs/` and the spending is in `evals/spending.json`.