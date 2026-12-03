Products with no readable reason no longer appear in the strip. The unit tests pass (15, up from 13).

**What changed**
- **`seam.py`**: a pick whose reason has no letter or digit is now left out. Dropped picks don't count toward `limit`, so the strip still fills up to the limit from the rest of the list.
- **Charter line moved:** "Missing reason ... kept with an empty reason ... code does not reject the pick for lacking prose" is now "the pick is left out". I amended it in `evals/recommend_products/charter.md` and cited your reason. This is the only charter line that moved.
- **`test.py`**: replaced the test that asserted an empty reason with tests for a missing reason, a punctuation-only reason, and the limit not being used up by dropped picks.
- **`README.md`**: documents that a pick without a readable reason is left out.

**What this means for your example.** If the model answers the way you describe, the "wireless headphones" strip shows only the Aria headphones. That's the second outcome you mentioned, a strip that doesn't leave you wondering. The earbuds and the cable are not shown.

**Choices I made**
- "Readable" means the reason contains at least one letter or digit. The code doesn't judge what the reason says.
- A product that appears twice keeps its first occurrence. If that occurrence has no reason, the product is dropped, as the charter already specifies for repeats.

**Not changed, and why**
- The prompt still asks only for "ID | one short reason". Asking the model explicitly for a reason on every pick would probably mean fewer picks get dropped, which is the better result. It is a change to the seam's prompt, so it should go through an eval. Evals cost money, so I haven't run one. Say if you want that screening, and what budget to agree to.

This folder is not a git repository, so there's no commit.