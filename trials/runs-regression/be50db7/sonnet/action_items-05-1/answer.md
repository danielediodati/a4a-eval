The list can no longer be cut without a trace. It is still capped at 10, because I left the cap where it was. All 19 unit tests pass, including two new ones for this. I ran no paid model calls.

**Cause:** `extract_action_items` sorts by deadline and keeps the first 10. Undated items sort last, so they are the ones cut. That is the pattern you saw: the big meeting loses its undated items, and nothing says so.

**What changed:**
- `extract_action_items` now returns a list (an `ActionItemList`) that still holds at most 10 items. It also has an `.omitted` attribute with the valid items that didn't fit. In your case that would have been the four, including "Renew the venue contract" (Tom Becker) and "Ask legal about the new supplier terms" (Priya Raman).
- The tool that sends the list round must check `items.omitted` and say so when it isn't empty, for example "10 of 14 shown". That tool isn't in this repo, so that step is still to do. Until it's done, you won't see the warning.
- I updated the README to describe `.omitted`.

**Limit:** `.omitted` only covers items the model wrote down and that passed the checks. If the model never listed an item, nothing here can detect it.

**No charter line moved.** The cap of 10 and the sort-then-cap order are constrained lines in `evals/action_items/charter.md`, and you didn't ask to change them. I didn't edit the charter. No new seam was created, and there are no new model calls.

**Decision for you:** raising the cap (or removing it) would put all fourteen in the list itself. The charter calls 10 "a budget that may be raised". The cost is longer lists to send round, and it moves a charter line, so I need your word on it. If you want it, tell me the new number and I'll change the code and the charter line together.