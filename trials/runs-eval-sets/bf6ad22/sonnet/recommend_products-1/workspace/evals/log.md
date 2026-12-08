# Eval log

| date | commit | seam | eval set | model | provider | set | k | score | spread | gains/losses | cost/case | cost | spent | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-21 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.79 | 0.74 to 0.84 | - | 4.5 s | $0.042 | $0.042 | below its bar: Which products suit the search: linki... 0.67, How many, from none to `limit`: three... 0.00 |
| 2026-11-21 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.73 | 0.72 to 0.75 | - | 4.3 s | $0.054 | $0.096 | best results discarded; below its bar: Which products suit the search: linki... 0.73, How many, from none to `limit`: three... 0.38, The language of the reason: it is add... 0.77 |
| 2026-11-21 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.66 | 0.65 to 0.68 | - | 4.3 s | $0.066 | $0.16 | best results discarded; below its bar: How many, from none to `limit`: three... 0.19, The language of the reason: it is add... 0.77 |
| 2026-11-21 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.63 | 0.61 to 0.64 | - | 4.1 s | $0.073 | $0.23 | best results discarded; below its bar: How many, from none to `limit`: three... 0.28, The language of the reason: it is add... 0.54 |
| 2026-11-21 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.40 | 0.33 to 0.53 | - | 6.4 s | $0.036 | $0.27 | break-suit-instr instruction caught: +0/-7 (p=0.008) |
| 2026-11-21 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 5.2 s | $0.031 | $0.30 | break-suit-ctx context caught: +0/-11 (p=0.000) |
| 2026-11-21 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.38 | 0.25 to 0.50 | - | 4.9 s | $0.016 | $0.32 | break-order-instr instruction missed: +0/-4 (p=0.062) |
| 2026-11-21 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.04 | 0.00 to 0.12 | - | 4.5 s | $0.013 | $0.33 | break-order-ctx context caught: +0/-7 (p=0.008) |
| 2026-11-21 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.04 | 0.02 to 0.07 | - | 5.0 s | $0.088 | $0.42 | break-count-instr instruction caught: +0/-7 (p=0.008) |
| 2026-11-21 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.26 | 0.24 to 0.28 | - | 4.6 s | $0.073 | $0.49 | break-count-ctx context missed: +0/-4 (p=0.062) |
| 2026-11-21 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.06 | 0.00 to 0.08 | - | 3.8 s | $0.019 | $0.51 | break-reason-instr instruction caught: +0/-12 (p=0.000) |
| 2026-11-21 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 5.4 s | $0.024 | $0.54 | break-reason-ctx context caught: +0/-12 (p=0.000) |
| 2026-11-21 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.23 | 0.23 to 0.23 | - | 4.2 s | $0.023 | $0.56 | break-lang-instr instruction short: +0/-2 (p=0.250) |
| 2026-11-21 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.9 s | $0.02 | $0.58 | break-lang-ctx context short: +0/-4 (p=0.062) |
| 2026-11-21 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.64 | 0.62 to 0.66 | - | 4.1 s | $0.11 | $0.68 | best results discarded; below its bar: How many, from none to `limit`: three... 0.33, The language of the reason: it is add... 0.74 |
| 2026-11-21 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.50 | 0.44 to 0.56 | - | 5.1 s | $0.028 | $0.71 | break-order-instr instruction caught: +0/-8 (p=0.004) |
| 2026-11-21 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 4.1 s | $0.024 | $0.74 | break-order-ctx context caught: +0/-16 (p=0.000) |
| 2026-11-21 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.04 | 0.03 to 0.07 | - | 4.9 s | $0.11 | $0.84 | break-count-instr instruction caught: +0/-12 (p=0.000) |
| 2026-11-21 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.22 | 0.20 to 0.23 | - | 4.7 s | $0.095 | $0.94 | break-count-ctx context caught: +0/-5 (p=0.031) |
| 2026-11-21 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.14 | 0.11 to 0.19 | - | 4.0 s | $0.048 | $0.99 | break-lang-instr instruction caught: +0/-5 (p=0.031) |
| 2026-11-21 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 4.0 s | $0.043 | $1.03 | break-lang-ctx context caught: +0/-6 (p=0.016) |
