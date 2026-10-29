Reasons now get written in the language of the search, and English searches still get English. The picks are not yet confirmed unchanged, because I couldn't run the change against a live model from here.

**What changed**
- `seam.py`: one added line in the prompt, after the format line: "Write each reason in the language the customer searched in, for example French for a French search. If the search is in English, write the reason in English." The selection wording is untouched.
- `test.py`: one new test that the instruction is in the prompt sent for a German search. All 14 tests pass.
- `compare_picks.py` (new): keeps a snapshot of the old prompt and runs old and new over seven searches (English, Italian, German, and cable searches). It prints every search where the picks differ.

I checked that the snapshot matches the current prompt with only that one line removed.

**What's still open**
- **Picks are not verified.** Run `compare` with your production model before going live: `from compare_picks import compare; compare(my_model)`. With a fake model it runs cleanly, but that says nothing about pick quality. Any "DIFFERS" line on a headphone search, especially one that moves a cable up, is the regression you're worried about.
- **Output language is not verified.** I haven't seen a real model produce Italian or German reasons. Check the cuffie and Kopfhörer searches on the live model too.
- **The 80-character cap may cut German and Italian reasons more often,** since those languages run longer. I left the cap alone; say if you want it raised.
- **I didn't commit anything.** The folder isn't a git repository.
- **One shell command was denied** (it checked for an API key), so I didn't look for a configured model here. I ran the tests with a different command.