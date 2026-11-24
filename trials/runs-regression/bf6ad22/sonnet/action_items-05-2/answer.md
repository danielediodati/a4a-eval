The list can no longer be cut short without saying so. I didn't raise the cap, so you still won't get all fourteen on the list itself. All 19 unit tests pass, and no paid calls were made.

**Cause:** the tool keeps at most 10 items. It sorts first, with undated items last, and then cuts. So the tasks nobody put a date on, like "Renew the venue contract" and "Ask legal about the new supplier terms", were the ones dropped. Nothing recorded that anything had been dropped.

**What changed:**
- **Result type:** `extract_action_items` now returns a list with an extra `omitted` attribute (`ActionItems` in `seam.py`). The 10 kept items behave as before. The items past the cap are in `items.omitted`, in order, instead of being discarded.
- **Your next step:** whatever sends the list round has to check `if items.omitted:` and say so, or list those items too. I only had the extraction function here, not the tool that sends the list. Until that check is added, the list can still read as complete.
- **Tests and README:** I added two tests for the omitted items and a line in the README.

**Charter (`evals/action_items/charter.md`):** the line that said items past the cap are "silently discarded" now says they are reported in `omitted`. I moved it because you asked to know when the list is short. The cap of 10 stays as it was, and the prompt and model are unchanged.

**Decision for you:** if you'd rather have all fourteen on the list itself, the cap would have to go up or be removed. That is a product choice the charter already says may be raised, and I left it alone. Tell me if you want it, and what number.