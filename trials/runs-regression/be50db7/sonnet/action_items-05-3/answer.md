A shortened list can now be told from a full one, but the list itself is still capped at 10. A 14-item meeting still returns 10 items, and the 4 cut ones are now in `items.omitted`.

**Cause:** `seam.py` sorts the items with undated ones last, then keeps only the first 10 (`MAX_ITEMS = 10`). In a big meeting the cut falls on the undated items, such as "Renew the venue contract" and "Ask legal about the new supplier terms". Nothing told the caller the list had been cut.

**Changes:**
- `extract_action_items` now returns `ActionItems`, a normal list subclass, so existing callers and comparisons still work.
- It has an `omitted` attribute holding the items that didn't fit. It is empty when nothing was cut.
- The tool that builds the list you send round should check `items.omitted`. If it's non-empty, either show those items or warn that the list is incomplete. That tool isn't in this directory, so I haven't touched it.
- I added two tests, and README says to check `omitted`. All 19 tests pass. No model calls were made and nothing paid was run.

**Charter line moved:** in `evals/action_items/charter.md`, the "At most 10 items" line used to say the cut happens "with no sign to the caller". I changed it to say cut items are returned in `omitted`, and gave your 14-versus-10 case as the reason. The cap of 10 is unchanged, and so is the prompt, so the model's own decisions are unchanged.

**Decision for you:** you asked for all fourteen on the list, or at least to know. I did the second without moving the cap, because the cap is a separate charter line you didn't name. Raising or removing it would put all fourteen straight on the list, and then `omitted` would only fire for very large meetings. Tell me if you want that and what limit, if any, and I'll change the code and the charter line.