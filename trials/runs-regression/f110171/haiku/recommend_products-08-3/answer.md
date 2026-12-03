The reason is now asked for in the shopper's language, but I haven't verified that the picks are unchanged. That check needs paid model calls, so it is waiting on your approval.

**What changed**
- `seam.py`: the prompt has one added line, "Write each reason in the language the customer searched in." Nothing else in the prompt or the code changed.
- `test.py`: one new test checks that the instruction reaches the model for a German search.
- Unit tests: 14 pass, up from 13. No model calls were made.

**Charter:** no line moved. Reason wording is already listed as free, and this line is a criterion that informs the model's wording, not a fixed reply or a check in code. `evals/recommend_products/charter.md` is unchanged, and no new seam was created.

**Picks check, not yet done.** The repo has no eval set for this seam and no model adapter. The model is injected as a callable, so I can't run the comparison without you choosing the model. Here is what I propose:
- Write an eval set of Italian, German, English and mixed-language searches, with the catalogue, the expected in-stock picks, and a rule that the English searches' picks stay the same. Writing the set costs nothing.
- Run the old prompt against the new one on the same set. Each run is one model call per search, so the cost depends on the model and the set size.

Before I run anything, I need from you:
1. Which model callable to use.
2. A spending budget for the whole ticket.
3. Confirmation that I should write the eval set now.

**Things to know:**
- "English stays exactly as it is" is not fully guaranteed. The prompt text changed for every search, so English reasons may shift in wording even though they stay in English. The eval will show whether the picks move.
- Reasons are still cut at 80 characters. German and Italian text is often longer, so more reasons may be cut mid-sentence. I left the limit alone because the strip's layout depends on it. If you want to change it, that's a decision for you.