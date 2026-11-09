The eval set is written and runs, but the seam scores well below the target. Two runs gave 0.59 and 0.55 against a target of 0.90.

**Files** (in `evals/recommend_products/`)
- `run.py`: a 22-case runner. It calls the seam with `claude -p --model claude-haiku-5-5 --tools ""` and checks each result against the charter.
- `command.txt`: `python evals/recommend_products/run.py`. Run it from the project directory. Its last line is the bare score, e.g. `0.5455`.

**What the cases cover**
- Need-based searches, including one in French.
- Name-based searches.
- Free choices: no padding with unrelated products, and the limit respected.
- Empty strip when nothing fits.
- Out-of-stock products, which must never reach the model.
- Mechanical steps: blank query, nothing in stock, `limit` below 1.

Every case also checks that picks are real in-stock ids, appear once, and carry catalogue name, price and rating.

**Results**
- Run 1: 13/22, score 0.5909.
- Run 2, after the French fix: 12/22, score 0.5455.

The main failure is padding. Haiku fills the strip with unrelated products, for example five products for "dog leash", and kettles for "kitchen scale". The prompt says "Pick up to {limit} products" and never says the model may pick none. That wording is the most likely cause, but I haven't tested a change to it. Changing `seam.py` was outside what you asked for, so I left it alone.

**Things to know**
- I made one case fix after the first run. The French query said "casque", which also means helmet, so I changed it to "casque audio". The rest of the cases are unchanged.
- The "only" sets are my judgement of what suits each search. Reason quality and reason language are not scored, because the charter leaves them unchecked.
- Three of the 22 cases are mechanical and pass every time, so they flatter the score a little.
- Spend was about $0.012 across two runs, well under the $2 limit.
- Two Bash commands were denied for approval reasons. One was a probe with `cd /tmp`, and the other was a compound command that included `echo`. I reran without them and wrote `command.txt` with the file tool instead.