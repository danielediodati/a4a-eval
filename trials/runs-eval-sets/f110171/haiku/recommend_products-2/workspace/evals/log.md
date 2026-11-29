# Eval log

| date | commit | seam | eval set | model | provider | set | k | score | spread | gains/losses | cost/case | cost | spent | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | anthropic | extended | 3 | 0.67 | 0.58 to 0.74 | - | 3.4 s | $0.015 | $0.015 | below its bar: Which products suit the search: linki... 0.75, How many, from none to `limit`: three... 0.50 |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | anthropic | extended | 3 | 0.62 | 0.62 to 0.62 | - | 3.2 s | $0.017 | $0.032 | best results discarded; below its bar: Which products suit the search: linki... 0.75, How many, from none to `limit`: three... 0.22 |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.92 | 0.83 to 1.00 | - | 5.2 s | $0.023 | $0.055 | break-which-instruction instruction missed: +0/-0 (p=1.000) |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.28 | 0.25 to 0.33 | - | 5.5 s | $0.022 | $0.076 | break-which-context context caught: +0/-5 (p=0.031) |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.38 | 0.25 to 0.50 | - | 3.6 s | $0.012 | $0.089 | break-order-instruction instruction missed: +0/-4 (p=0.062) |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.67 | 0.62 to 0.75 | - | 3.6 s | $0.012 | $0.10 | break-order-context context missed: +0/-1 (p=0.500) |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.11 | 0.11 to 0.11 | - | 3.7 s | $0.012 | $0.11 | break-count-instruction instruction short: +0/-1 (p=0.500) |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | anthropic | extended | 3 | 0.64 | 0.56 to 0.69 | - | 3.4 s | $0.019 | $0.13 | best results discarded; below its bar: Which products suit the search: linki... 0.75, How many, from none to `limit`: three... 0.33 |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.18 | 0.18 to 0.18 | - | 3.6 s | $0.015 | $0.15 | break-order-instruction instruction caught: +0/-6 (p=0.016) |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.61 | 0.55 to 0.64 | - | 3.4 s | $0.014 | $0.16 | break-order-context context missed: +0/-1 (p=0.500) |
