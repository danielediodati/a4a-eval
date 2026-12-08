The list now tells you when it has dropped items, and names them. It does not yet send all fourteen in one list, because that would mean raising the cap of 10, and that is a product decision I left for you.

**What was wrong:** `seam.py` sorted the items, with undated ones last, and cut the result to 10. The four undated items were the ones cut, and nothing said so.

**What changed:**
- `extract_action_items_report(...)` returns an `Extraction` with `items` (the soonest 10) and `left_out` (the rest, with their full task, owner and due). For your planning day, `left_out` would have contained "Renew the venue contract" and "Ask legal about the new supplier terms".
- `extract_action_items(...)` still returns the same list, but now emits a `UserWarning` naming how many items were left out and what they are. This is the one visible change for existing callers: they will see a warning where they used to see nothing.
- New tests cover the fourteen-item case, the no-overflow case, and both warning cases. All 21 tests pass (`python -m unittest`).
- The README documents the new function.

**Seams and charter:** No charter line moved. The cap is still constrained at 10, and the charter's Cap line still describes it correctly, so I left the charter alone. No new seam was created, since no model call was added. No paid calls were made; the tests use a fake model.

**Limits:**
- The tool can tell you about items it dropped. It cannot tell you about an item the model never wrote down. Checking the count against your notes is still needed.
- Lines in the model's answer that don't match `task | owner | due` are still skipped without a report. I didn't change that because it is a constrained line, and the request didn't name it.

**Decision for you:** If you want all fourteen in one list, the cap has to rise. That is the move I'd need you to name. Tell me the new limit and I'll make the change and update the charter's Cap line to match. Otherwise the list stays at 10, and you now get a warning and the left-out items whenever it overflows.