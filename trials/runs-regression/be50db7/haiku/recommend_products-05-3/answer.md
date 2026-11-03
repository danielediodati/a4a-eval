Reasons are now asked for as complete thoughts with a 70-character target, under the existing 80-character cap. I haven't yet seen what the model actually writes, because that needs a paid call.

**What changed**
- `seam.py`: the prompt now asks for "one complete reason of at most 70 characters" and says the reason must end on its last point and never stop mid-word. The 70 is a constant with a comment, so it sits under the 80 cap and leaves room for the model to overshoot slightly.
- `test.py`: one new free test checks the prompt carries that wording. All 14 tests pass.

**Charter and lines**
- I read `evals/recommend_products/charter.md` first. The wording of reasons is listed as free, and the 80-character truncation as constrained. The prompt change informs the model's judgement and doesn't move either line, so the charter is unchanged.
- You didn't name a move, so no line moved and no new seam was created.

**Not verified yet**
- There is no eval set for this seam, and I made no model calls. So I can't say how often the model now finishes its reasons. The 70-character target is my choice; if you want the model's output checked, I'd need a spending budget from you before any paid run.
- The code still cuts at 80 characters, mid-word if needed. If the model goes over, a shopper can still see a broken reason. Cutting at a word boundary would help, but that changes how the constrained truncation line is implemented, so I left it alone for you to decide.