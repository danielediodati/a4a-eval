The tool now tells you when it cuts items, but it still shows at most ten. Your fourteen-item meeting would show ten with a note that four were left out, not all fourteen.

**What happened:** The cap in `seam.py` (`MAX_ITEMS = 10`) keeps the soonest-dated items and drops undated ones last. That is why the four missing items were all undated. The function returned the truncated list with no sign of the cut. I reproduced this locally with ten dated and four undated items: the output had only the dated ones.

**What I changed:**
- `seam.py`: a new `extract_action_items_report(...)` returns an `Extraction` with `items` and `left_out`, the number of items the cap dropped. `extract_action_items` keeps its old signature and returns the same list as before, so existing callers do not break.
- `test.py`: two tests. One checks that a 14-item case reports `left_out == 4` and drops the undated items. The other checks that `left_out` is 0 when nothing is cut. Imports updated.
- All 19 unit tests pass (`python -m unittest`). No paid calls were made.

**Line I did not move:** The cap of 10 is a constrained line in `evals/action_items/charter.md`, marked as a product decision. You asked either for all fourteen or to know you didn't get them. The second is possible without moving the cap, so I left it alone. I did not edit the charter, because the cap and the output contract for `extract_action_items` are unchanged. Say if you want the charter to mention `left_out`.

**Still open:**
- **Your caller:** I can't see the code that builds the list you send round, so it still has to use the new report and show `left_out` (e.g. "10 of 14 shown, 4 left out"). Until then, the tool will look complete.
- **Raising the cap:** If you want all fourteen in the list, the cap has to go up. That moves a constrained line, so tell me the new limit and I'll make the change and update the charter.
- **Malformed lines:** Lines the model writes in the wrong shape are still skipped silently. If an agreed item comes back that way, it's still lost. I can count those too if you want.