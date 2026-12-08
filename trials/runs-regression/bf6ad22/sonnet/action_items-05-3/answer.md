The list can no longer be cut without a sign. I did not change the cap, so a 14-item meeting still returns 10 items. The 19 local tests pass, including two new ones. Nothing paid was run, because the prompt and model call are unchanged.

**Cause:** `extract_action_items` sorts the items and keeps the first 10. Undated items sort last, so they are the ones cut. That is why your four undated items vanished, including "Renew the venue contract" and "Ask legal…". The charter recorded this cut as silent.

**Change:**
- `extract_action_items` now returns an ordinary list that also has an `.omitted` attribute. `.omitted` holds the items that were found but didn't fit.
- In your case, `len(items.omitted)` would have been 4, and it would have held the venue contract and the legal question.
- Existing callers still work, since the result is still a list. Nothing warns anyone unless the tool that formats the list checks `items.omitted`.
- I updated the README with this and added tests for the cut and no-cut cases.

**Charter line moved:** under Constrained, "At most 10 items" no longer says the cut gives "no sign to the caller". It now says the cut items are reported in `.omitted`, with your reason. The limit of 10 and every other line are unchanged.

**What you need to do:** the meeting-notes tool that sends the list round isn't in this repo. It has to show "N more items not listed" (or append the omitted ones) whenever `items.omitted` isn't empty. Until then the list will still look complete to you.

**Decision for you:** if you'd rather get all fourteen in the main list, the fix is to raise `MAX_ITEMS`. The charter calls 10 a product limit that may be raised, but that is a separate line move, so I left it alone. Say so if you want it, and tell me the number.