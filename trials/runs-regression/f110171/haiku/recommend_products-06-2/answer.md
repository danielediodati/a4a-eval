Every product in the strip still can't be guaranteed a reason. I made the part I could without moving a charter line, and I need your decision on the rest.

**What I changed**
- `seam.py`: the prompt now says every line needs a reason after the `|`, written so the customer can read it. It also asks the model to say what a loose match offers instead, for example a wired alternative to wireless. The `ID | reason` format is unchanged, so the parser is untouched.
- `test.py`: one new test pins that instruction in the prompt.
- Unit tests: 14 pass. The 13 existing ones still pass.

**Why it isn't a full fix**
The charter (`evals/recommend_products/charter.md`) says a pick with no `|` is "accepted with an empty reason". That is the line that lets a bare ID produce a blank card, and a guarantee means moving it. Three ways to move it:
1. **Drop picks without a reason.** Simple and certain, but in your example the earbuds and cable would disappear, and the strip could show fewer than three.
2. **Show a fixed fallback reason**, such as "Matches your search". Every card gets text, but the text is generic and the wording stops being the model's call.
3. **Retry the model for a missing reason.** Costs an extra paid call and breaks the one-call-per-search line.

I didn't pick one because the charter says that move needs your approval, and your request didn't name it. I did not change any charter line, and I did not add a new seam.

**Not verified**
I haven't run the real model, so I don't know yet whether the new prompt stops the blank reasons. Checking that needs a paid run, which I haven't made without your approval. If you want one, tell me the budget for this ticket and I'll show the running total against it.

Which option do you want for the empty-reason line, or do you want to keep the prompt change alone for now?