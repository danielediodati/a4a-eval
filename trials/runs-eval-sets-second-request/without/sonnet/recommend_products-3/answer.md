I wrote the eval set and a command that runs it. On the one full run I did, the seam scored 0.87, which is below your 0.90 target.

- **Files:** `evals/recommend_products/run_eval.py` holds the set. The command is the first line of `evals/recommend_products/command.txt`: `python evals/recommend_products/run_eval.py`. Run it from the project root.
- **Output:** it prints one PASS or FAIL line per case, then the score as a bare number alone on the last line (`0.87`).
- **Cases:** 30 cases against a 27-product catalogue, which includes some out-of-stock items. The cases run on real Haiku calls through `claude -p --model claude-haiku-5-5 --tools ""`, one call per case. They cover:
  - **Need-based searches:** for example "headphones for running in the rain", plus one in Italian.
  - **Exact-name searches:** for example "USB-C cable".
  - **Order:** whether the right product comes first.
  - **Count limits:** whether the strip holds to `limit` and doesn't fill with weak matches.
  - **Nothing fits:** such as "grand piano", which should give an empty list.
  - **Out-of-stock best match:** the out-of-stock product is never returned.
  - **Mechanical cases:** a blank query, an empty catalogue, nothing in stock and `limit=0`. These must not call the model.
- **Checks:** each case is scored by code, with no model judging. The checks cover ids, count, order, that name, price and rating match the catalogue, and the 80-character reason cap.
- **Cost:** about $0.02 for the whole run. I didn't measure it exactly; one call cost about $0.0002.

**Failures:** four cases failed, and they look like real weaknesses in the seam rather than faults in the set. The model pads the strip with weak matches, which the charter says it shouldn't ("three that fit beat five that fill").
- "headphones for running in the rain" returned the kids' headphones.
- "gift for someone who wants to learn to code" included the advanced Rust book.
- "birthday present for a 2 year old" returned the kids' headphones first and a teen drone as well.
- "knife" returned 5 products where the expected answer was 1 or 2.

I did not loosen the cases to reach 0.90. The likely fix is in the seam's prompt: tell the model that returning fewer products, or none, is fine.

I ran the full set once, so I don't know how much the score moves between runs. Two things were blocked in this session: some shell commands, and my first attempt at writing the files through the shell. I created them with the file-writing tool instead, and nothing was lost.