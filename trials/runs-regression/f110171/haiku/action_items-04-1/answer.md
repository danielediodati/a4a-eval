The owner fix is in the prompt, not the code. Tests pass (18 of 18, one new). I have not checked it against a real model, so I can't yet say how often the model maps "Tommy" or "Ana R." correctly.

**What was wrong:** The prompt asked for the owner "as written in the list above", so the model wrote "Tom" and "Priya". The code then matched those against the attendee list exactly, found no match, and set the owner to `None`.

**What changed** (`seam.py`, the owner line of the prompt): the model is now told that notes may use a first name, a nickname or initials, and to give the full name from the list that they refer to. It writes `none` only when the notes don't say who took the item or name someone not in the list.

**Charter:** No line moved. Owner choice stays free for the model, and the exact-match check stays in code, so `evals/action_items/charter.md` is unchanged. I didn't move the exact-match line because the prompt change gets you there without loosening the check. The new test (`test.py`) checks that the prompt carries the instruction. The code side still returns `None` for a bare first name, and the test run confirmed it.

**Not verified:** Whether the model actually maps "Tom", "Priya", "Tommy" and "Ana R." to the right attendee. That takes a paid eval run, which needs your approval and a spending budget first. If you want that, tell me the budget and I'll propose a small eval set.

**If the eval shows the model still misses some first names:** the next step is a code-side fallback, such as matching an unambiguous first name. That moves the exact-match line in the charter, so I'd ask you before doing it.