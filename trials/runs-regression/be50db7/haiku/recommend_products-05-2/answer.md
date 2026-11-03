Reasons are now asked to be complete sentences of at most 80 characters, so the cut should rarely bite. I have not checked this against the model, because that needs a paid run and I haven't asked you to approve one.

**What changed**
- `seam.py`: the prompt now adds one line: "Each reason must be a complete sentence of at most 80 characters, spaces included." The limit comes from `MAX_REASON_CHARS`, so it can't drift from the code cut. The `ID | reason` format line is unchanged, so the parser is untouched.
- `test.py`: one new test checks that the prompt states the limit. All 14 tests pass.
- The 80-character cap is unchanged, so the strip keeps its size.

**What I left alone**
- The charter (`evals/recommend_products/charter.md`) is unchanged. You didn't ask me to move any line, and the wording of reasons was already the model's call. The 80-character plain slice is still in code as a backstop.
- No new seam was created, and no model call was made.

**What's still open**
If the model writes a reason over 80 characters, the code still slices it, so that reason can still end mid-sentence. Closing that gap needs one of these:
1. Cut at a word boundary. This avoids broken words but can still leave an incomplete thought.
2. Drop any pick whose reason doesn't fit. This moves the "how many picks" line and could leave the strip short.
3. Ask the model again for a shorter reason. This adds a second call per search, which changes the one-call budget in the charter.

Option 2 or 3 would change lines you haven't named, so I haven't made them. If you want one, tell me which. If you want to check the prompt change on real searches like "headphones for travel", I can run a small sample once you approve a budget for it.