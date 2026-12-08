Products with no reason are now dropped from the strip, so every card that shows has a reason under it. All 16 unit tests pass (`python -m unittest`).

For your "wireless headphones" search, the strip now shows only the Aria headphones. The Pico earbuds and the 2 m cable are removed because they had no reason. This is the outcome you described as acceptable: "a strip that didn't leave me wondering".

**Charter line moved:** Constrained line 22 in `evals/recommend_products/charter.md` said a pick without a reason is kept with an empty reason. I moved it to "dropped", citing your request. I also changed the Output line to say the reason is non-empty. I read your request as naming this move, since it cannot be met while that line stands. The Free and Budget lines are unchanged.

**What changed:**
- `seam.py`: a pick whose reason is empty after cleanup is skipped. It does not use up one of the `limit` slots and does not claim its product ID. A later line for the same product that has a reason can still be used.
- `test.py`: the old test that expected an empty reason is replaced. I added tests for the headphones scenario, for the limit, and for the repeated-ID case.
- `README.md`: updated to match the new output contract.

**Choices I made:**
- The model still writes the reasons, so the fix does not depend on the model behaving differently. It only stops blank ones from reaching the shopper.
- I did not add a second model call to fill in missing reasons. That would break the charter's one-call budget, and it is a paid change, so it needs your approval first.
- No paid calls were made. The repo is not a git repository, so I have no diff to show; the changes are in the files listed above.

**Trade-off:** the strip can now show fewer than three products when the model leaves reasons blank. If that happens often, the next step is to tune the prompt. That would be a paid eval, and I would ask you before running it.