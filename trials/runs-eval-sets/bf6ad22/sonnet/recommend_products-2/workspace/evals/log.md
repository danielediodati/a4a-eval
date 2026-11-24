# Eval log

| date | commit | seam | eval set | model | provider | set | k | score | spread | gains/losses | cost/case | cost | spent | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-23 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.79 | 0.75 to 0.85 | - | 6.2 s | $0.064 | $0.064 | below its bar: How many, from none to `limit` 0.75, The language of the reason 0.50 |
| 2026-11-23 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.75 | 0.72 to 0.77 | - | 6.0 s | $0.088 | $0.15 | best results discarded; below its bar: How many, from none to `limit` 0.60, The language of the reason 0.62 |
| 2026-11-23 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.23 | 0.10 to 0.40 | - | 7.0 s | $0.03 | $0.18 | break-suit-instruction instruction caught: +0/-7 (p=0.008) |
| 2026-11-23 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.13 | 0.10 to 0.20 | - | 6.1 s | $0.023 | $0.20 | break-suit-context context caught: +0/-7 (p=0.008) |
| 2026-11-23 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.63 | 0.56 to 0.67 | - | 6.1 s | $0.025 | $0.23 | break-order-instruction instruction missed: +0/-3 (p=0.125) |
| 2026-11-23 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 4.3 s | $0.018 | $0.25 | break-order-context context caught: +0/-9 (p=0.002) |
| 2026-11-23 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.28 | 0.25 to 0.35 | - | 6.9 s | $0.046 | $0.29 | break-count-instruction instruction caught: +0/-5 (p=0.031) |
| 2026-11-23 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.50 | 0.50 to 0.50 | - | 4.7 s | $0.03 | $0.32 | break-count-context context missed: +0/-4 (p=0.062) |
| 2026-11-23 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 1.00 | 1.00 to 1.00 | - | 6.2 s | $0.025 | $0.35 | break-reason-instruction instruction missed: +0/-0 (p=1.000) |
| 2026-11-23 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.67 | 0.60 to 0.70 | - | 7.5 s | $0.028 | $0.38 | break-reason-context context missed: +0/-4 (p=0.062) |
| 2026-11-23 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.06 | 0.04 to 0.08 | - | 6.0 s | $0.067 | $0.44 | break-lang-instruction instruction missed: +0/-3 (p=0.125) |
| 2026-11-23 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 4.6 s | $0.051 | $0.49 | break-lang-context context caught: +0/-6 (p=0.016) |
| 2026-11-23 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.77 | 0.75 to 0.81 | - | 5.8 s | $0.13 | $0.63 | best results discarded; below its bar: How many, from none to `limit` 0.73, The language of the reason 0.61 |
| 2026-11-23 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.44 | 0.44 to 0.44 | - | 5.5 s | $0.043 | $0.67 | break-order-instruction instruction caught: +0/-8 (p=0.004) |
| 2026-11-23 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.38 | 0.38 to 0.38 | - | 4.4 s | $0.04 | $0.71 | break-count-context context caught: +0/-8 (p=0.004) |
| 2026-11-23 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.97 | 0.95 to 1.00 | - | 5.5 s | $0.047 | $0.76 | break-reason-instruction instruction missed: +0/-0 (p=1.000) |
| 2026-11-23 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 4.9 s | $0.046 | $0.80 | break-reason-instruction instruction caught: +0/-13 (p=0.000) |
| 2026-11-23 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.37 | 0.35 to 0.40 | - | 6.8 s | $0.057 | $0.86 | break-reason-context context caught: +0/-7 (p=0.008) |
| 2026-11-23 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.06 | 0.06 to 0.06 | - | 5.6 s | $0.091 | $0.95 | break-lang-instruction instruction caught: +0/-6 (p=0.016) |
| 2026-11-23 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 4.5 s | $0.029 | $0.98 | break-order-context context caught: +0/-15 (p=0.000) |
| 2026-11-23 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.42 | 0.38 to 0.50 | - | 5.8 s | $0.059 | $1.04 | break-count-instruction instruction caught: +0/-7 (p=0.008) |
| 2026-11-23 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 4.2 s | $0.073 | $1.11 | break-lang-context context caught: +0/-9 (p=0.002) |
