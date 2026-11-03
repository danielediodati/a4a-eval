Products with no reason are now left out of the strip, so a search can show fewer than three cards, but never a card with a blank line under it. The unit tests pass (15 of 15, up from 13).

**What changed**
- `seam.py`: a model line with no `|`, or with a reason that is blank after whitespace is collapsed, is skipped. Reason text is still collapsed and capped at 80 characters.
- `test.py`: the old test that expected an empty reason now expects the product to be dropped. I added tests for a blank reason and for a shorter strip with a reason on every card.
- `evals/recommend_products/charter.md`: the line "a pick with no `|` is accepted with an empty reason" moved to "dropped". It is marked as a move you requested, with the reason you gave. I also added "non-empty reason" to the output description.
- `README.md`: says products without a reason are left out.

**Which line moved:** the empty-reason line, from accepted to dropped. Your request named it: every product in the strip should come with a reason. I did not change the prompt, the model's wording, the ordering, or the count rule.

**Choices you may want to redirect**
- A product whose first line has no reason is treated as already seen, so a later line for it with a reason is ignored. This keeps the charter's "first occurrence wins" rule as written. If you would rather the later reasoned line count, that is a small change to the charter line too.
- The 80-character cut can still end mid-word. I left it, since the charter lists it as a layout limit.

**Not verified:** I did not run a live model, because that would be a paid call and needs your approval and a budget first. So I can't say what the model returns for "wireless headphones" today. If it writes reasons for all three products, nothing changes. If it skips the earbuds and cable, the strip shows only the Aria headphones.

No git repository here, so nothing was committed.