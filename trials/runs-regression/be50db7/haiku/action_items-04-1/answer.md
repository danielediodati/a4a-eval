Owners now come from the prompt, so "Tom" should come out as Tom Becker. I haven't confirmed that with a real model.

**What changed**

- `seam.py`: the owner instruction in the prompt now asks for the full name copied exactly from the attendee list. It says the notes may use only a first name, a nickname or initials, and to give the full name of the one person they refer to. It also says "none" when nobody took the task or it isn't clear who did.
- `test.py`: one new test checks that the prompt carries that instruction. All 18 tests pass.

A stub model that returns the full names gives your example: the quote to Ana Ruiz by 2026-03-06, the venue to Tom Becker, and the badges to Priya Raman.

**What I did not change**

- The owner check is still an exact match against the attendee list, so a bare "Tom" is still dropped. Matching first names in code would loosen a constrained line in `evals/action_items/charter.md`, and your request didn't name that move, so I left it alone.
- The charter is unchanged. Its Free line already gives the owner choice to the model, so nicknames fit there. If you want that written down explicitly, tell me and I'll amend the charter.
- No new seam was created.

**Not verified**

- I made no model calls, because each one costs money and needs a budget you agree to first. The unit tests can't show how the model resolves "Tommy" or "Ana R.".
- There is no eval set for this seam yet. Checking the prompt change against real notes would mean creating one and agreeing a budget first. I can set that up if you want it.
- This directory isn't a git repo, so I haven't committed anything.