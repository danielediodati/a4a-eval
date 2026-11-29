# Eval log

| date | commit | seam | eval set | model | provider | set | k | score | spread | gains/losses | cost/case | cost | spent | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | anthropic | extended | 3 | 0.83 | 0.82 to 0.86 | - | 3.1 s | $0.013 | $0.013 | below its bar: Which products suit the search: linki... 0.88, How many, from none to `limit`: three... 0.75 |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.62 | 0.62 to 0.62 | - | 4.8 s | $0.013 | $0.026 | suit-instruction instruction missed: +0/-3 (p=0.125) |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.04 | 0.00 to 0.12 | - | 5.7 s | $0.015 | $0.041 | suit-context context caught: +0/-7 (p=0.008) |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 1.00 | 1.00 to 1.00 | - | 2.7 s | $0.0048 | $0.046 | order-instruction instruction missed: +0/-0 (p=1.000) |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.17 | 0.12 to 0.25 | - | 4.2 s | $0.01 | $0.056 | count-instruction instruction short: +0/-3 (p=0.125) |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.75 | 0.62 to 0.88 | - | 2.7 s | $0.0064 | $0.062 | count-context context missed: +0/-1 (p=0.500) |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | anthropic | extended | 3 | 0.86 | 0.84 to 0.86 | - | 3.1 s | $0.017 | $0.08 | best results discarded; below its bar: How many, from none to `limit`: three... 0.67 |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.53 | 0.53 to 0.53 | - | 5.1 s | $0.025 | $0.11 | suit-instruction instruction caught: +0/-7 (p=0.008) |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.13 | 0.07 to 0.20 | - | 5.9 s | $0.027 | $0.13 | suit-context context caught: +0/-12 (p=0.000) |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 1.00 | 1.00 to 1.00 | - | 2.7 s | $0.0068 | $0.14 | order-instruction instruction missed: +0/-0 (p=1.000) |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.11 | 0.08 to 0.17 | - | 4.1 s | $0.013 | $0.15 | count-instruction instruction caught: +0/-6 (p=0.016) |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.47 | 0.33 to 0.58 | - | 2.7 s | $0.0076 | $0.16 | count-context context missed: +0/-3 (p=0.125) |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | anthropic | extended | 3 | 0.82 | 0.77 to 0.84 | - | 3.0 s | $0.018 | $0.18 | best results discarded; below its bar: How many, from none to `limit`: three... 0.56 |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.49 | 0.47 to 0.53 | - | 4.9 s | $0.023 | $0.20 | suit-instruction instruction caught: +0/-6 (p=0.016) |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.11 | 0.07 to 0.13 | - | 5.9 s | $0.025 | $0.22 | suit-context context caught: +0/-12 (p=0.000) |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.97 | 0.92 to 1.00 | - | 2.8 s | $0.0084 | $0.23 | order-instruction instruction missed: +0/-0 (p=1.000) |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.06 | 0.00 to 0.12 | - | 4.1 s | $0.017 | $0.25 | count-instruction instruction caught: +0/-5 (p=0.031) |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.54 | 0.50 to 0.56 | - | 2.7 s | $0.0095 | $0.26 | count-context context missed: +0/-1 (p=0.500) |
