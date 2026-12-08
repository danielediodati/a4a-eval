Reasons are now asked to be complete thoughts within the 80-character limit, but I haven't confirmed the model actually complies. The 14 local tests pass, including a new one that checks the prompt states the limit.

**What changed**
- `seam.py`: the prompt now asks for "a complete thought that makes its point, in at most 80 characters including spaces", and tells the model to use fewer words rather than run past the limit. The number comes from `MAX_REASON_CHARS`, so the prompt and the cap can't drift apart.
- `test.py`: one new test checks that the prompt states the limit. I also imported `MAX_REASON_CHARS` for it.

**Charter:** no line moved. The reason wording is free and the 80-character cap stays constrained in code, so I left `evals/recommend_products/charter.md` alone. No new seam was created.

**What's still open**
- The code still cuts any reason the model writes over 80 characters, mid-word if needed. The prompt makes that much less likely, but nothing guarantees it. Guaranteeing complete reasons would mean changing the constrained Reason line in the charter (for example, dropping or re-asking for an over-long reason instead of cutting it). I haven't done that because you didn't ask for it. Say if you want it.
- I haven't run the change against a real model. Checking how often reasons now fit would take a paid eval run, which needs your approval and a budget first.