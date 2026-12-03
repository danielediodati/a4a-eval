Your missing four were dropped on purpose by a fixed limit, and nothing reported it. I've fixed the reporting part: a shortened list now says it's shortened. The list itself still holds at most 10 items, so this alone won't get you all fourteen.

**Why it happened:** the tool keeps at most 10 follow-ups. It sorts them by deadline with undated ones last, then cuts the list at 10, so in a big meeting the undated items are the ones that go. That's how "Renew the venue contract" and "Ask legal about the new supplier terms" were lost. The model did find them.

**What I changed:**
- **`seam.py`:** the result is still an ordinary list, so existing callers keep working. It now also reports:
  - `omitted`: how many items were cut
  - `found`: the total found
  - `complete`: whether nothing was cut

  For your planning day, it would have said 10 shown, 4 omitted, 14 found, not complete.
- **`test.py`:** four new tests, including your planning-day case (10 dated items plus 4 undated, among them the venue contract). All 21 tests pass. Nothing paid was run; only the code around the model changed, not the prompt.
- **`README.md`:** tells callers to check `complete` before the list goes out as the full set, and to show the count when it's false (e.g. "10 of 14 follow-ups shown, 4 undated ones not listed").

**What's still missing:**
- **The meeting-notes screen has to show the warning.** This code only reports the count. Until the screen displays it, you won't see it.
- **The limit of 10 is unchanged.** The design notes for this component list it as a fixed rule. I can make the shortening visible without touching it, so I left it alone. Raising the limit, or removing it, is what would put every follow-up from a planning day in your list. That's a one-line change if you want it; just say so and I'll update the code and the design notes together.
- **Not every loss is caught.** The count covers only items the model found and the limit then cut. If the model overlooks an item in very long notes, or writes one in an unreadable format, it still disappears without a count.