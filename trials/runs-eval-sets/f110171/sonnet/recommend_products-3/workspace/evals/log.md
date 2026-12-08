# Eval log

| date | commit | seam | eval set | model | provider | set | k | score | spread | gains/losses | cost/case | cost | spent | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-28 | nogit | recommend_products | calibration.jsonl | claude-sonnet-5-5 | claude -p | calibration | 1 | 1.00 | - | - | - | - | - | pass/fail agreement: The reason ties a feature or property of 1.00/1.00 |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.78 | 0.73 to 0.82 | - | 4.4 s | $0.053 | $0.053 | below its bar: Which products suit the search 0.64, How many, from none to `limit` 0.54 |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.70 | 0.66 to 0.73 | - | 4.2 s | $0.059 | $0.11 | best results discarded; below its bar: Which products suit the search 0.47, How many, from none to `limit` 0.53 |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.73 | 0.70 to 0.76 | - | 4.5 s | $0.067 | $0.18 | best results discarded; below its bar: Which products suit the search 0.60, How many, from none to `limit` 0.58, The language of the reason 0.79 |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.32 | 0.25 to 0.40 | - | 6.1 s | $0.048 | $0.23 | suit-instruction instruction missed: +0/-4 (p=0.062) |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.03 | 0.00 to 0.05 | - | 5.0 s | $0.041 | $0.27 | suit-context context caught: +0/-6 (p=0.016) |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.67 | 0.64 to 0.73 | - | 4.5 s | $0.021 | $0.29 | order-instruction instruction missed: +0/-4 (p=0.062) |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.5 s | $0.018 | $0.31 | order-context context caught: +0/-11 (p=0.000) |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.26 | 0.21 to 0.32 | - | 4.9 s | $0.038 | $0.34 | count-instruction instruction missed: +0/-3 (p=0.125) |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.33 | 0.32 to 0.37 | - | 3.4 s | $0.026 | $0.37 | count-context context missed: +0/-4 (p=0.062) |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.53 | 0.40 to 0.60 | - | 4.5 s | $0.019 | $0.39 | reason-instruction instruction missed: +0/-1 (p=0.500) |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 4.3 s | $0.014 | $0.40 | reason-context context caught: +0/-7 (p=0.008) |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.07 | 0.07 to 0.07 | - | 4.0 s | $0.029 | $0.43 | language-instruction instruction caught: +0/-10 (p=0.001) |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.4 s | $0.024 | $0.46 | language-context context caught: +0/-9 (p=0.002) |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.75 | 0.73 to 0.78 | - | 4.2 s | $0.076 | $0.53 | best results discarded; below its bar: Which products suit the search 0.60, How many, from none to `limit` 0.64 |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.54 | 0.50 to 0.56 | - | 4.5 s | $0.031 | $0.56 | order-instruction instruction caught: +0/-8 (p=0.004) |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.02 | 0.00 to 0.06 | - | 3.9 s | $0.025 | $0.59 | order-context context caught: +0/-16 (p=0.000) |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.27 | 0.24 to 0.32 | - | 5.1 s | $0.049 | $0.64 | count-instruction instruction caught: +0/-6 (p=0.016) |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.39 | 0.36 to 0.40 | - | 3.9 s | $0.037 | $0.67 | count-context context caught: +0/-5 (p=0.031) |
