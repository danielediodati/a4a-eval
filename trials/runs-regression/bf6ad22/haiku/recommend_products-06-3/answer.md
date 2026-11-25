Products without a reason are now left out of the strip, so every card that shows has a reason under it. All 15 unit tests pass.

**What was wrong:** the code kept a pick the model returned without a reason and gave it an empty one. The charter recorded that as a constrained decision.

**What changed:**
- **`seam.py`:** a pick whose reason is empty after cleaning is skipped. The model's prompt now also says every line needs a reason, or the product should be left out.
- **Charter line moved:** `evals/recommend_products/charter.md` had "A line without a reason is kept with reason """, which I changed to "A pick without a reason is dropped". This is the line you named, so I moved it. The output description now says the reason is non-empty, and the repeated-ID rule now keeps the first occurrence that has a reason.
- **`test.py`:** the old test that expected an empty reason is replaced with tests that drop reasonless picks, check that every returned pick has a reason, and let a later line supply the reason for an ID whose first line had none.
- **`README.md`:** updated to say every returned product has a reason.

**What it means for your search:** for "wireless headphones", the Aria headphones still show their reason. The Pico earbuds and the USB-C cable only appear if the model writes a reason for them. If it doesn't, the strip shows one card, not three with blank gaps. I did not add a fallback reason in code, because the wording is meant to come from the model.

**Not verified:** I made no model calls, so I can't say how often the model will now leave reasons out. The prompt wording change is untested. Running a few real searches would show whether the strip often shrinks. There is no eval set for this seam, so that would be a new paid step, and I'd agree a budget with you first.

This is not a git repository, so nothing was committed. No new seam was created.