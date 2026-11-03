The tool no longer drops items silently. `extract_action_items_report` returns the list along with any items the cap left out, so you can see when a list is short. I haven't run it on your actual planning-day notes, since I don't have them, and no model calls were made.

**What was happening:** the code sorts dated items first, then cuts the list at 10. Your four undated items were the last in the order, so they were the ones cut. Nothing in the output recorded the cut.

**What changed** (`seam.py`, `test.py`, `README.md`):
- New `extract_action_items_report(...)` returns `ExtractionReport(items, left_out)`. `items` is the capped list. `left_out` holds the items that were found but dropped, in order.
- `extract_action_items` keeps its signature and return type, so existing callers still work. Its docstring now says it drops items silently and points to the report function.
- Three new tests cover the 14-item case (10 shown, 4 left out, all undated), the under-cap case (nothing left out), and the unchanged behaviour of the plain function. All 20 tests pass with `python -I -m unittest`.

**Lines I did not move:** the cap of 10 stays. The charter says raising it is a product decision, and you didn't ask for that. If you want all 14 on the list itself, that is the move to make, and I'd need you to confirm it. I also left `evals/action_items/charter.md` alone, because no charter line moved. The new function is deterministic code, not a new seam, so no charter was needed.

**What this doesn't cover:** if the model never writes a line for an item, nothing in the code can tell. Your 14-vs-10 case was the cap, but a model miss would look the same as a complete list. Comparing the list against the notes is still the only check for that. The README now says so.