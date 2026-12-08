The model is now asked for reasons that fit in 80 characters and read as complete sentences, so the strip should stop cutting them off mid-word. I haven't yet confirmed this with the real model, and the 80-character cut is still in place as a backstop.

**What was wrong:** `seam.py` wrote the model's reason in full and then cut it to 80 characters, so any reason longer than that was chopped wherever the 80th character fell.

**What I changed:**
- `seam.py`: the prompt now asks for "one complete sentence of at most 80 characters that makes its point in full". The limit comes from `MAX_REASON_CHARS`, so the number lives in one place.
- `test.py`: one new free test checks that the prompt carries that instruction.
- The unit tests pass: 14 of 14, with no model calls.

**Which lines moved:** none. The charter at `evals/recommend_products/charter.md` is unchanged. The reason's wording stays free, and the cut to 80 characters stays in code. Telling the model the limit informs its judgement rather than taking the cut over. No new seam was created.

**What isn't verified:**
- Whether the model actually writes short enough sentences. The repo has no eval set for this seam, and running the model costs money, so I haven't run it.
- If the model still writes a reason over 80 characters, the code still cuts it mid-word. Removing that cut would mean changing a constrained line, which you didn't ask for, so I left it.

If you want this checked with the real model, I'd suggest one paid run over a small set of catalogue searches, with the cost agreed up front. Tell me a budget and I'll propose the run.