The follow-up list no longer gets cut short. It now includes every action item the model finds, so your planning day would have given you all fourteen.

**Why items went missing:** the code kept only the first 10 items and dropped the rest without saying so. It sorts dated items first and undated ones last, so the undated ones were always the ones cut. With 14 agreed items, four of them undated, you got exactly the ten dated ones. That's why short meetings were fine and only the long ones lost things, and why it was always tasks like "Renew the venue contract" that disappeared.

**What changed:**
- `seam.py`: the 10-item limit (`MAX_ITEMS`) is gone and the full list is returned, still in deadline order with undated items last.
- `test.py`: the test for the old limit is replaced by one that copies your planning day (14 items, 4 undated, including Tom's and Priya's). It checks that all 14 come back with the four undated ones at the end. All 17 tests pass.
- `README.md`: no longer says "at most 10".

**The rules file for this feature changed too.** The project keeps a file, `evals/action_items/charter.md`, saying which choices are left to the AI model and which are fixed in code. It listed the 10-item limit as a fixed rule that deliberately discarded extra items. Because you asked for every follow-up, I replaced that rule with "no limit on the number of items" and wrote down your reason: the list is sent round as the full set, so it has to cover everything agreed, even if that makes it longer. I also removed the part of the file about the AI deciding which undated items survive the limit, since there's no limit any more.

**What this doesn't cover:**
- The code still skips any line in the model's answer that doesn't come back as "task | owner | due". Your report doesn't suggest that caused the problem, but if the model ever garbled a line, that item would still disappear without a note. I haven't changed this because it's a separate rule in the rules file that you didn't ask to change. If you want those skipped lines counted or flagged too, tell me and I'll do that next.
- This feature has no set of real test meetings to check the AI against, and I ran nothing that costs money. The change only stops the code discarding items after the model answers; what the model is asked and how it answers are unchanged, so the free unit tests cover it.