# action_items eval set

Direction: the set measures the four free lines of `charter.md` on the seam's model, claude-haiku-5-5 through `claude -p` with no tools. It does not measure the constrained lines: those belong to the project's tests (`test.py`).

Run: `python evals/action_items/run.py` from the project root (see `command.txt`). Breaks: `python evals/action_items/run.py --break all`. Free checks: `python evals/action_items/run.py --check`. Grader unit tests: `python -m unittest evals/action_items/test_grader.py`.

## Bars

**These bars are proposed, not confirmed.** They were written after the first run of the set, which the skill's honesty rules do not allow; the user should confirm them or set others.

| behaviour | charter line | bar | reason |
|---|---|---|---|
| reading | What counts as an action item | 0.85 | a decision, an opinion or a finished task listed as an action item sends people after work nobody agreed to |
| wording | How the task is worded | 0.85 | a task in "will" or narrative form still reads, but the wording is what the charter leaves to the model: a drift to narrative is what this bar catches |
| owner | Who the owner is | 0.85 | an owner dropped from the list leaves an item unassigned; two of the cases fail by code (`owner-03`, `owner-04`), which the charter itself marks "not yet in code" |
| due | What deadline the notes mean | 0.85 | a deadline read wrongly sends the team to the wrong day |

## Graders

All four are deterministic, with no model judge, so there is nothing to calibrate:

- **reading**: the items must match the expected commitments one for one (by keyword), with no extra items, and no forbidden word in any task.
- **wording**: every item is short (at most 12 words) and opens with a base-form verb: a proxy for an imperative sentence. The grader does not check meaning, and a sentence with no verb-led opening can still fail.
- **owner**: the item matched by keyword has the expected owner. A case with several owners expects both names, and fails by code, since the seam holds one name at most.
- **due**: each matched item has the expected date (or none).

## Known failures

A case that does not pass on every run of the seam as it is, is a known failure. Its score counts in its behaviour's score, and is left out of every break's comparison. The runner marks these in its summary.

## Cases known to fail from the code

These fail on the seam as the code stands, not because of the model: the charter says the code does not yet support them.

- `owner-04`: several owners. The seam keeps one name at most.
- `owner-03`: an owner who is not an attendee. The seam sets such an owner to None. (The model also dropped this item in some runs.)

## Breaks

Each free line has an instruction break and a context break, in `breaks.jsonl`. Breaks are applied in memory to the prompt the seam builds, and `seam.py` is never edited. A break is caught when at least five steady cases (passing on every run of the seam as it is) fail under it: a sign test on the flips, p = 0.5^5 ≈ 0.03.
