The eval set is written and runs. The seam scores **0.53** on it, well under the 0.90 target.

**What's there** (in `evals/recommend_products/`):
- **`command.txt`:** line 1 is `python evals/recommend_products/run_eval.py`. Run it from the project root. It prints a PASS/FAIL line per case, then the cost, then the score alone on the last line.
- **Cases:** `cases.json` has 32 cases against a 35-product catalogue in `catalog.json`. Two products are out of stock.
- **Regenerating:** `make_set.py` generates both JSON files, and `run_eval.py` is the runner. The runner calls `claude -p --model claude-haiku-5-5 --tools ""` from a scratch directory, once per search, and checks the picks with code.
- **What each case checks:** the product that must appear, the products that are acceptable at all, and who comes first. Cases where nothing in the catalogue fits expect an empty list.
- **Scope:** I left out the mechanical steps from the charter (blank search, `limit` below 1, list markers, reason cut-off), since `test.py` already covers them. The cases cover the model's judgment: need-to-product matching, ordering, count, and returning nothing.

**Why it scores low:** the model pads the strip up to `limit` instead of stopping at the products that fit. The charter says three that fit beat five that fill.
- **No-match searches:** "tent for camping" got five unrelated products, and "asdfghjkl" got five random ones.
- **Padded results:** "dumbbells" got a keyboard and a skillet. "Video calls" got headphones. "Neck pain from my laptop" got a yoga mat and dumbbells.
- **Likely cause:** the prompt in `seam.py` says "Pick up to N products… that best match" and gives no permission to return fewer or none. I didn't change `seam.py`, since you asked only for the eval set.

**Judging the cases:** after the first run I loosened some allowed lists where the model's picks were defensible. For example, a waterproof pouch for a rainy-run search, or a French press for tea. I kept the cases where the extra picks were clearly unrelated. The score is from a single run per case, so expect a few points of noise between runs.

**Cost:** about $0.03 in total for the two full runs, against your $2 limit.