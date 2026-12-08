The eval set is written. The command is `python evals/action_items/score.py`, and it is the first line of `evals/action_items/command.txt`. It scores **0.57** against your 0.90 target. The last line of its output is the bare number.

**What the score means**
- Each case runs 3 times, and the score is the average share of cases that pass.
- A full run takes about 75 Haiku calls and costs about $0.02. I spent about $0.03 of the $2 in all.
- The seam is called as `claude -p --model claude-haiku-5-5 --tools ""`.
- If a case fails, the command prints its id and the reason before the score.

**Files**
- All of it is in `evals/action_items/`: `cases.jsonl`, `eval.md` (target 0.90), `system.py`, `grader.py` and `score.py`.
- I couldn't copy the stock `run_evals.py` runner, because the Bash tool denied it. `score.py` is self-contained instead, so the log and best-result tracking that runner does isn't there.

**Cases:** 24 in total, 13 of them core (one per charter line, including the budget line).
- 22 of the 24 are built from the charter.
- 2 come from project material: the README and `test.py` example (ai-014), and one case that also draws on the README (ai-001 is built, ai-014 is the project one). Nothing in the project held real notes or logs, and you gave no examples.

**Charter lines, by core case**
- **What counts as an action item:** ai-001.
- **Task wording:** ai-002.
- **Owner:** ai-003 (owner who isn't an attendee).
- **Deadline meaning:** ai-004.
- **Item without owner or date stays:** ai-005.
- **Due date is real and not before the meeting:** ai-006.
- **Rejected date doesn't look like none:** ai-007.
- **120-character cut:** ai-008.
- **No cap:** ai-009 (13 items).
- **Same task and owner listed once:** ai-010.
- **Dated items first, soonest first:** ai-011.
- **Pipeline rules (empty notes return `[]` with no call):** ai-012.
- **Budget of one call:** ai-013.
- The non-core cases ai-014 to ai-024 add more on the same lines: decisions, opinions and done work, owners, relative dates, a year boundary, a date correction, and a rejected date.

**Graders:** all deterministic, so there is no model judge and nothing to calibrate.
- Every case is checked for:
  - one call at most;
  - no call on empty notes;
  - task of 120 characters or fewer;
  - short imperative wording;
  - no duplicate task for the same owner;
  - a real due date that isn't before the meeting;
  - dated items first and sorted.
- Cases with `expected` are also checked on task keywords, owner and due date.
- I ran the grader on 14 outputs I spoiled on purpose, one fault each. It failed every spoiled one and passed the good ones.

**Cases that fail from the start**
- **ai-003, ai-019:** the code sets any owner who isn't an attendee to `None`, and the prompt tells the model to do the same. The charter says owners can be anyone.
- **ai-018:** several owners on one item. The model splits it into one item per person, so it doesn't match.
- **ai-007, ai-024:** a rejected due date comes out identical to no date.
- **ai-009:** the cap of 10 cuts a list of 13.

**Failures from the model:**
- Haiku often writes tasks like "Priya will draft…" instead of an imperative. Across the 24 cases, 8 of them (ai-001, 002, 006, 008, 013, 020, 022, 024) fail at least once for this reason.
- ai-005 also failed in two of its three runs for a reason I didn't find out.
- ai-006 and ai-022 (a meeting on 2026-12-29 with a due date of 5 January) fail every run for this same wording problem, not because of anything I expected from the charter.

**Not covered:** I can't make the real model produce badly formed lines on demand, so "lines not in `task | owner | due` form are skipped" has no case of its own. `test.py` already covers it.