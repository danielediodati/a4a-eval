The eval set is written and runs, but the seam scores well below the target. Across three runs the score was 0.46, 0.58 and 0.50, against a target of 0.90.

**What I wrote** (all in `evals/recommend_products/`):
- `cases.json`: a 19-product shop with two out-of-stock items, and 26 cases. 22 judge the model on fit, count and order, with some cases expecting an empty list. 4 are mechanical: blank search, nothing in stock, `limit` 0, and the prompt containing all in-stock products and no out-of-stock ones.
- `run.py`: calls `claude -p --model claude-haiku-5-5 --tools ""` for each case, then runs the real `recommend_products`. It checks the charter's contract on every case (ids in stock and unique, `limit` respected, catalogue fields unchanged, one-line reason of at most 80 characters, model called the right number of times) plus each case's expectations. The last line is the score as a fraction from 0 to 1.
- `command.txt`: first line is `python evals/recommend_products/run.py`, to be run from the repo root.

**Why it fails:** the misses are mostly the model, not the harness. Haiku fills the strip to `limit` with unrelated items: a skillet for "sharp knife for chopping", a garden pad for "fresh vegetables", a rain jacket for "telescope for stargazing". It also lists a "none match" note and then returns picks anyway. In one case, a chatter line that starts with a product id (`S-110 | Hmm…`) is accepted as a pick. The prompt says "up to N", and nothing in the seam stops over-filling. I did not change `seam.py`. Fixing this means a stricter prompt or a way for the model to return nothing, and that is your call.

**Decisions to check:**
- I corrected one expectation after the first run. `headphones-keyword` allowed the wired earbuds but not the running earbuds, which are the same kind of product. Nothing else was loosened.
- The score is noisy (about ±0.05 across runs), so one run says little. The 4 mechanical cases always pass, which lifts the total. The model-judged score is 9–11 of 22.
- Some judged expectations are strict. The weighted blanket for yoga and the splash-proof earbuds for "keep dry" are debatable, and I kept them.
- Score is printed to three decimals so rounding can't make a near-miss look like a pass.

**Cost:** about $0.02 of paid calls in total, well under the $2 limit. One Bash call was denied for its `cd /tmp` part, so I reran the check without it.