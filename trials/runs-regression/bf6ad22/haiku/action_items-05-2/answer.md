The tool now tells you when it has dropped items, and it returns the dropped ones. It still keeps only ten, so the full fourteen are not in the main list.

**What was going wrong:** `extract_action_items` ends with `items[:MAX_ITEMS]` and `MAX_ITEMS = 10`. Items are sorted dated-first, so the cut removes the undated ones. That matches your four missing items exactly. Nothing reported the cut.

**What changed:**
- `seam.py`: a new `extract_action_items_report` returns an `Extraction` with `items` (the 10 kept) and `omitted` (everything past the cap). The existing `extract_action_items` keeps its signature and returns the same list as before.
- `test.py`: two new tests. One reproduces your case (ten dated plus four undated items, with the four undated reported as omitted). One checks that `omitted` is empty when everything fits. All 19 tests pass (17 before).
- `README.md`: a short note on the new function.

**What I did not change:** the ten-item cap. The charter lists it as a product decision and the README states it as a contract, and your request allowed the "at least know that I didn't" outcome, so I left it alone. If you want all fourteen in the main list, the cap is the line that has to move. Tell me the new limit (or that there should be none) and I'll make that change and update the charter's cap line with your reason.

**Also:** no model calls were made, so nothing was spent and no new seam was created. The charter at `evals/action_items/charter.md` is unchanged, since its lines still hold. The new function is deterministic code around the same model call. Your sending process should print the `omitted` list under the main one; that is the piece that stops the silent loss.