# Eval log

| date | commit | seam | eval set | model | provider | set | k | score | spread | gains/losses | cost/case | cost | spent | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-19 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.74 | 0.73 to 0.77 | - | 3.8 s | $0.043 | $0.043 | below its bar: Which products suit the search 0.50, How many, from none to `limit` 0.50, The language of the reason 0.70 |
| 2026-11-19 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.67 | 0.60 to 0.80 | - | 4.3 s | $0.02 | $0.063 | break-01 instruction missed: +0/-0 (p=1.000) |
| 2026-11-19 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.03 | 0.00 to 0.10 | - | 5.6 s | $0.023 | $0.086 | break-02 context caught: +0/-5 (p=0.031) |
| 2026-11-19 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.58 | 0.50 to 0.62 | - | 4.4 s | $0.017 | $0.10 | break-03 instruction missed: +0/-4 (p=0.062) |
| 2026-11-19 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 4.8 s | $0.016 | $0.12 | break-04 context caught: +0/-8 (p=0.004) |
| 2026-11-19 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.25 | 0.25 to 0.25 | - | 4.9 s | $0.018 | $0.14 | break-05 instruction short: +0/-2 (p=0.250) |
| 2026-11-19 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.33 | 0.25 to 0.38 | - | 5.6 s | $0.02 | $0.16 | break-06 context short: +0/-2 (p=0.250) |
| 2026-11-19 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 2.7 s | $0.011 | $0.17 | break-07 instruction caught: +0/-8 (p=0.004) |
| 2026-11-19 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.17 | 0.12 to 0.25 | - | 5.0 s | $0.016 | $0.18 | break-08 context caught: +0/-7 (p=0.008) |
| 2026-11-19 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.13 | 0.10 to 0.20 | - | 3.4 s | $0.019 | $0.20 | break-09 instruction missed: +0/-4 (p=0.062) |
| 2026-11-19 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.07 | 0.00 to 0.20 | - | 5.0 s | $0.023 | $0.23 | break-10 context caught: +0/-5 (p=0.031) |
| 2026-11-19 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.71 | 0.65 to 0.75 | - | 4.1 s | $0.063 | $0.29 | best results discarded; below its bar: Which products suit the search 0.56, How many, from none to `limit` 0.62, The language of the reason 0.62 |
| 2026-11-19 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.69 | 0.62 to 0.75 | - | 4.3 s | $0.031 | $0.32 | break-01 instruction missed: +0/-0 (p=1.000) |
| 2026-11-19 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.02 | 0.00 to 0.06 | - | 5.3 s | $0.035 | $0.35 | break-02 context caught: +0/-8 (p=0.004) |
| 2026-11-19 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.72 | 0.69 to 0.77 | - | 4.3 s | $0.024 | $0.38 | break-03 instruction missed: +0/-4 (p=0.062) |
| 2026-11-19 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 6.0 s | $0.025 | $0.40 | break-04 context caught: +0/-13 (p=0.000) |
| 2026-11-19 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.19 | 0.19 to 0.19 | - | 5.4 s | $0.038 | $0.44 | break-05 instruction caught: +0/-7 (p=0.008) |
| 2026-11-19 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.33 | 0.31 to 0.38 | - | 5.0 s | $0.034 | $0.48 | break-06 context caught: +0/-6 (p=0.016) |
| 2026-11-19 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.2 s | $0.01 | $0.49 | break-07 instruction caught: +0/-8 (p=0.004) |
| 2026-11-19 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.08 | 0.00 to 0.12 | - | 4.6 s | $0.015 | $0.50 | break-08 context caught: +0/-8 (p=0.004) |
| 2026-11-19 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.12 | 0.12 to 0.12 | - | 4.0 s | $0.03 | $0.53 | break-09 instruction caught: +0/-6 (p=0.016) |
| 2026-11-19 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.06 | 0.00 to 0.12 | - | 4.8 s | $0.034 | $0.56 | break-10 context caught: +1/-9 (p=0.011) |
| 2026-11-19 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.74 | 0.72 to 0.77 | - | 3.9 s | $0.071 | $0.64 | best results discarded; below its bar: Which products suit the search 0.64, How many, from none to `limit` 0.62, The language of the reason 0.56 |
| 2026-11-19 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.64 | 0.55 to 0.77 | - | 4.0 s | $0.038 | $0.67 | break-01 instruction missed: +1/-1 (p=0.750) |
| 2026-11-19 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.65 | 0.63 to 0.68 | - | 4.5 s | $0.037 | $0.71 | break-03 instruction caught: +0/-7 (p=0.008) |
