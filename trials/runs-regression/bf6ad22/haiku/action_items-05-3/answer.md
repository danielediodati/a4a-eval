The list can no longer drop items without saying so. `extract_action_report` returns the 10 soonest items plus a `left_out` list of everything the cap cut, so you can see which items are missing. All 21 unit tests pass, including a new case shaped like your planning day: 14 items, 4 undated, with the 4 showing up in `left_out`.

**What was wrong:** the cap of 10 is applied after sorting, and undated items sort last, so the cap cut exactly the items you lost. The old function returned only the 10 with no sign that more existed.

**What I changed (in `seam.py`, `test.py`, `README.md`):**
- New `extract_action_report(...)` returns `Extraction(items, left_out)`. `items` is the capped list and `left_out` holds the rest, soonest first.
- `extract_action_items` still returns the plain capped list, so existing callers are unaffected.
- README documents the new function and says to check `left_out` before sending a list.

**Choices I made:**
- **I kept the cap at 10.** You asked for either all fourteen or knowing some were missing, and the second works without changing the cap. The charter marks the cap as a product decision, so I left it alone. If you want every item on the list, that means lifting the cap, which is your call; tell me and I'll do it.
- **I didn't change the charter.** No line moved, and the cap line still describes what happens. You may want to add a line to its Output section about `left_out`.
- **No paid calls.** Only the free unit tests ran.

**Limits:**
- The report only catches items cut by the cap. If the model left items out of its answer altogether, the code can't see them. Only someone reading the notes can catch that.
- Lines that fail the `task | owner | due` format are still skipped without a count.
- I can't see your original run, so I can't say whether the four were cut by the cap or never written by the model. Your original notes, with the raw model answer if you saved it, would settle that. Rerunning the model would cost money, so I'd need your approval first.