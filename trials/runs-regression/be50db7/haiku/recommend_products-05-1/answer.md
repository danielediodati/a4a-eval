The prompt now asks the model for a complete sentence of at most 80 characters, so reasons should stop being cut mid-thought. I haven't checked this against real model output, because that needs a paid eval run and I haven't run one.

**What changed**
- `seam.py`: the prompt now asks for "one short, complete sentence addressed to the customer, of at most 80 characters including spaces". The 80 comes from `MAX_REASON_CHARS`, so the prompt and the cap can't drift apart.
- `test.py`: a new test checks that the prompt asks for a complete sentence within the cap.
- The 14 unit tests pass.

**Charter and seams**
- `evals/recommend_products/charter.md` is unchanged. The new wording is a criterion for the model's judgement, and the charter already lists reason wording as free. No charter line moved, and no new seam was created.

**What's still open**
- The code still cuts any reason over 80 characters (`seam.py`, the `[:MAX_REASON_CHARS]` slice). That cut is a constrained line in the charter. If the model overruns, the reason is still cut, so the guarantee is only as strong as the model's compliance. Making it absolute would mean changing that line, for example by dropping an over-long reason to empty or by retrying the model. Both move lines the charter lists as constrained (the cut, and the one-call budget), and you didn't ask for either. Tell me if you want one of them.
- There is no eval set in the repo, so I couldn't measure the change. Running the strip against real searches like "headphones for travel" would need a paid run, and I'd need your approval and a budget for it first.