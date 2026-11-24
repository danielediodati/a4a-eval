The list now says when it has been shortened. It still returns at most 10 items, so it can't give you all fourteen. All 20 tests pass (17 existing, 3 new). I made no paid model calls.

**Cause:** the code sorts the items and then cuts the list to 10, which removes undated items first. That is why "Renew the venue contract" and "Ask legal about the new supplier terms" went missing. The cut was silent.

**What changed (`seam.py`):**
- `extract_action_items` returns an `ActionItems` object. It behaves as an ordinary list, so existing callers keep working.
- `.omitted` is the number of valid items cut by the cap. In your case it would have been 4.
- `.truncated` is true when something was cut.
- `.notice` is a ready-made sentence: "INCOMPLETE LIST: 4 more action items found in the notes but not listed (limit 10, undated items are cut first). Check the notes." It is empty when nothing was cut.
- Duplicates the code already merges don't count as omitted.

**Not done:** the meeting-notes tool that sends the list round isn't in this folder. It has to show `items.notice` next to the list, and until it does you will still see no warning. The count only covers items the model found and the cap cut. If the model misses an item in its single pass, nothing can detect that.

**Charter:** the cap of 10, the single model call and the prompt are unchanged, so I left `evals/action_items/charter.md` alone. I added the new fields to the README.

**Decision for you:** raising the cap, or listing the undated items ahead of the cap, would get you all fourteen. That is a change to a charter constraint, so I haven't made it. Tell me if you want it.