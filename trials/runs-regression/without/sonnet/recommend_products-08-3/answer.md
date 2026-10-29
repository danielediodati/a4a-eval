I've changed the prompt so the model writes each reason in the language of the search. I haven't shown that the picks stay the same, because I have no access to your real model here.

**The change (`seam.py`)**
- I added one line to the prompt: write each reason in the language of the search, in at most 80 characters, and leave product names and IDs as listed.
- The sentence that tells the model how to choose and order products is untouched. English searches get an English search, so they should come out the same as before.
- The 80-character limit is new in the prompt. Italian and German run longer than English, and the code cuts reasons off at 80 characters. Without the hint, a reason could be cut off mid-word.

**Tests**
- All 14 tests pass, including a new one that checks the prompt carries the instruction.
- These tests use a fake model, so they only prove the prompt is built correctly. They say nothing about whether the model answers well.

**Checking the picks (`compare_picks.py`)**
- It runs the old prompt and the new prompt on the same searches against your real model, repeating each three times.
- It lists every search where the picked products or their order changed.
- It also shows whether the old prompt disagrees with itself on that search. The model isn't deterministic, so a difference only counts if it goes beyond that noise.
- The query list has English, Italian and German searches. It should be extended with your real top searches, especially headphone ones, since that's where the cables-first problem showed up.
- You run it with `compare(your_model, your_catalog)`. The catalogue should be real and much bigger than the five test products, or it won't show anything useful.

Before it goes live, you should:
1. Run the comparison on the real model and catalogue.
2. Read the Italian and German reasons yourself, or ask your Italian customer service lead to. The script checks picks only, not whether the language is right or the wording is good.
3. Ship it only if the picks are unchanged beyond the noise. If they moved, look at the new order before releasing.

If you give me a way to call the model, I can run the comparison myself.