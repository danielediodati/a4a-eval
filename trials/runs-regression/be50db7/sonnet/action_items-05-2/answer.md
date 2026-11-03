The tool no longer drops items without telling you, but it still returns at most 10. For your meeting you'd have got 10 items plus the 4 undated ones as a separate list, instead of 10 and no sign of the rest. The 19 unit tests pass. I haven't run it on real notes or a real model, so nothing paid was spent.

**Cause:** the list is capped at 10 (`MAX_ITEMS`). The cap is applied after sorting by deadline with undated items last. In a 14-item meeting, the undated items are therefore the ones cut. This is why "Renew the venue contract" and "Ask legal about the new supplier terms" went missing, and nothing recorded the cut.

**Change:**
- `extract_action_items` still returns a list of at most 10 items, so existing callers keep working. It is now an `ActionItemList`, which adds `.omitted`: the items the cap cut, in the same order.
- `.omitted` is empty when nothing was cut. If it isn't, the list is not the full set, and whatever sends it round should say so.
- `README.md` and the tests cover this. The new tests check that cut items appear in `.omitted` and that it is empty when the list fits.

**Charter:** the cap line in `evals/action_items/charter.md` (line 22) no longer says extra items are "silently discarded". It now says they are returned in `omitted`, with your reason: a list that reads as complete when it was shortened can't be trusted. I read "have known that I didn't" as naming that move. The other lines are unchanged. The cap is still 10, and the model's prompt and behaviour are untouched.

**Open:** this only makes the cut visible. The tool that sends the list round has to read `.omitted` and show it, for example as "4 more items not shown". That wiring isn't in this repo, so I haven't done it.