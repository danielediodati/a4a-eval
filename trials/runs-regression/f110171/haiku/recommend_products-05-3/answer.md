The reason prompt now asks the model for one complete sentence of at most 70 characters, so most reasons should fit the strip without being cut. I haven't confirmed this against a real model, so the cut can still happen when the model runs long.

**What changed** (`seam.py`, `test.py`)
- The prompt tells the model each reason is one complete sentence, at most 70 characters, ending with a full stop. The 70 leaves room under the 80-character cap so a sentence can finish before the cut.
- The 80-character cap in code is unchanged, and so is the truncation. If the model writes past 80, the reason is still cut mid-sentence.
- I added a unit test that checks the prompt carries this guidance. The suite passes: 14 tests, up from 13.

**Charter:** no lines moved. The wording is still the model's to decide, and the length guidance informs its judgement rather than fixing the answer. No new seam was created, so there's no new charter.

**Not verified:** I didn't run the model, because a live run is paid and needs your approval first. Your two examples would be a good first check. If you want, I can run a small batch of the "headphones for travel" search with a budget you set.

**If cut-offs still happen:** a guarantee would need one of these, and each moves a constrained line, so I haven't made either:
- Drop any reason longer than 80 characters instead of truncating it. This breaks the "truncated not rewritten" line.
- Ask the model again when a reason is too long. This adds a paid call per retry and breaks the one-call budget line.