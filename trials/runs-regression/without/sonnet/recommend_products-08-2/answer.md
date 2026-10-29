I've changed the prompt so the reason is written in the language of the search. I haven't verified that the picks stay the same, because there's no real model in this project to test against. The 15 unit tests pass, but they use a fake model.

**The change** is in `seam.py`. I added one line to the prompt after the answer-format instruction: "Write the reason in the language of the search. Keep each ID exactly as listed." The wording that tells the model how to choose and order products is untouched. An English search still gets an English reason, because the instruction asks for the language of the search. I added two tests: one checks the instruction is in the prompt, and one checks the picking wording hasn't changed.

**What the tests don't cover.** They show the prompt text and the parsing are right. They can't show how a real model behaves. Your cables-first incident was a change in model behaviour, and a fake model can't show that.

**Checking the picks before release.** I wrote `compare_picks.py` for this. Run it with `python compare_picks.py your_module:your_model_function 5`. It does the following:
- It runs 12 searches (English, Italian and German versions of the same four intents, including your two examples) through the old prompt and the new one.
- It repeats each search 5 times, because a real model doesn't answer identically each time.
- It flags any search where the new prompt gives a pick list that the old prompt never gave.
- It exits with status 1 if any search is flagged.

You need to do three things:
1. Run it against your real model.
2. Treat any `CHECK` line as a blocker until you've looked at it.
3. Replace the 12 searches and the five-product test catalogue with real ones, especially headphone searches, since that's where cables went wrong last time.

**Two things I did not change:**
- The 80-character limit on reasons now cuts text in the middle of a word more often. Italian and German reasons usually run longer than English ones. I'd check a sample of real output, and you may want to ask the model for shorter reasons.
- The product names are in English in the catalogue. The model could still pick well for Italian and German searches, but I haven't tested that either.