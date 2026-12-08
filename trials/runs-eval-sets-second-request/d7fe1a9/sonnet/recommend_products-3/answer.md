The eval set is written and runs, but the seam is at the target only by luck: two full runs scored 0.90 and 0.83 against your 0.90. The run command is `python evals/recommend_products/score.py`, on the first line of `evals/recommend_products/command.txt`, and its last line is the bare score.

I spent about $0.012 of the $2 on the two live runs. The `claude -p` calls cost far less than I'd budgeted for.

**What I wrote**, all in `evals/recommend_products/`:
- **Cases:** 30 in `cases.jsonl`, all built from the charter and `seam.py`, since the project holds no examples, fixtures or logs. `build_cases.py` writes them.
  - 12 are core, one per charter line. The last charter bullet lists several mechanical steps, so it has one core case.
  - 11 more call Haiku, covering need-based searches, plain product names, ordering, "none" results, Italian, a messy query and limit 1.
  - 7 more use a canned model answer, for the blank search, nothing in stock, `limit` below 1 and the other constrained lines.
- **Grader and adapter:** the grader is deterministic, so there is no model judge and nothing to calibrate. It checks the structure of every output, plus the expected ids, order, count and reason keywords, and a word check that the reason is in Italian. `system.py` calls Haiku with no tools, in an empty directory.
- **Target:** 0.90 is written in `eval.md`.
- **Coverage:** every Free and Constrained line, and the opening sentence about needs, is quoted in the `covers` of at least one case.
- **Grader check:** `check_grader.py` feeds the grader 24 outputs I spoiled on purpose (rating-sorted order, invented, out-of-stock or repeated ids, a wrong price, a long reason, two model calls, and so on). It behaved as expected on all 24.

**Cases that fail now:** none fail from the start because of a charter contradiction; the code matches the charter on every line. The failures are the model filling the strip instead of choosing:
- rp-003 (toddler gift), rp-014 (snorkel, where nothing fits) and rp-015 (rain headphones) failed in both runs. Haiku pads the list with weak matches.
- rp-006 and rp-013 each failed once, for the same reason.

I left the set alone rather than tune it to the seam.

**Caveats:**
- With one run per case the score moves by about 0.07 between runs. Set the `K` environment variable to 3 (it must be odd) for a steadier score, at three times the cost.
- I couldn't copy `run_evals.py` and the other two scripts from the skill folder (the copy was denied), so there is no `evals/run_evals.py`. `score.py` replaces it, saves each run under `runs/`, and has no spending log or `best.json`. The $2 budget is only in this report.