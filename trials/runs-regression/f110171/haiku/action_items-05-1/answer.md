The list drops items silently, and the fix now makes the drop visible. It does not yet give you all fourteen in one list, because that needs the cap moved, and I haven't moved it.

**What was happening:** `extract_action_items` sorts dated items first, then cuts to the 10-item cap. Undated items sort last, so they are the ones cut. That matches your count: the four missing items were all undated.

**What changed in `seam.py`:**
- New `extract_action_items_report(...)` returns an `ExtractionReport` with `items` (the 10 kept) and `omitted` (the rest, in the same order). You can list the omitted items under your follow-ups, e.g. "4 more agreed, not shown: ...".
- `extract_action_items` keeps its signature and output, but now emits a warning when items are left out. It says how many and points to the report function.

**Tests:** `test.py` has a fourteen-item case with four undated items. It checks that the report lists the four as omitted, that the plain call warns, and that no warning appears under the cap. All 21 tests pass. I ran only free local tests; no model calls were made.

**What I did not change:** the cap of 10 (`MAX_ITEMS`) is a constrained line in the charter, and your request doesn't name moving it. So the charter is unchanged, and no new seam was created.

**Caveats:**
- A Python warning only helps if your notes tool shows it. Calls that use the plain function still drop items; the reliable fix is to switch those callers to `extract_action_items_report` and show `omitted`.
- Returning all items would mean removing or raising the cap. That is a charter line, so the decision is yours. Do you want the cap removed so the list always covers everything, or raised to a value that fits your typical planning day?