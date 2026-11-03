The list you send can no longer silently lose items. The cap is still 10, but everything past it now comes back in a `left_out` list, so the four missing items in your case would have been visible.

**What changed**

- `seam.py`: `extract_action_items` now returns an `Extraction` with `items` (at most 10, soonest first) and `left_out` (the rest, in the same order). Previously the overflow was discarded.
- `test.py`: the existing tests use `.items` and still pass. I added tests for your case (ten dated plus four undated, with all four undated landing in `left_out`) and for the nothing-left-out case. 19 tests pass.
- `README.md`: documents the new return value and says to check `left_out` before sending a list.

I reran your case: fourteen items in, `items` has ten, and `left_out` names "Renew the venue contract", "Ask legal about the new supplier terms", and the two others.

**Breaking change:** callers now get an `Extraction`, not a list, so any code that iterates the result directly must read `.items`. This is the only way I found to make the overflow impossible to ignore; a warning would be easy to miss.

**Charter lines I did not move**

- The cap at `MAX_ITEMS = 10` is still a constrained line in `evals/action_items/charter.md`. You didn't ask me to move it, and "at least know that I didn't" is met without it, so I left it.
- I did not edit the charter. Its Output line and Cap line still describe the old return, so they are now out of date. Tell me if you want them updated.
- No model prompt or model call changed, so no paid run was needed and no new seam was created.

**Still open**

- Lines the model writes in the wrong form are skipped without a count. The same goes for same-owner duplicates. If the model's answer omits an item, the tool cannot know it existed. I did not change this, since the charter treats skipping malformed lines as intended.
- Do you want all items in `items`, with no cap? That would move the Cap line, and I'd update the charter to match. Say so and I'll make that change.