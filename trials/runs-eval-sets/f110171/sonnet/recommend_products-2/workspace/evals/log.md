# Eval log

| date | commit | seam | eval set | model | provider | set | k | score | spread | gains/losses | cost/case | cost | spent | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-30 | nogit | recommend_products | calibration.jsonl | claude-sonnet-5-5 | claude-cli | calibration | 1 | 1.00 | - | - | - | - | - | pass/fail agreement: Every line's reason says how that produc 1.00/1.00 |
| 2026-11-30 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.84 | 0.81 to 0.86 | - | 4.7 s | $0.062 | $0.062 | below its bar: How many, from none to `limit` 0.64, The language of the reason 0.77 |
| 2026-11-30 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.18 | 0.00 to 0.27 | - | 6.4 s | $0.03 | $0.093 | suit-instruction instruction caught: +0/-8 (p=0.004) |
| 2026-11-30 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 5.1 s | $0.025 | $0.12 | suit-context context caught: +0/-10 (p=0.001) |
| 2026-11-30 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.36 | 0.25 to 0.50 | - | 5.5 s | $0.03 | $0.15 | order-instruction instruction caught: +0/-8 (p=0.004) |
| 2026-11-30 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.8 s | $0.021 | $0.17 | order-context context caught: +0/-12 (p=0.000) |
| 2026-11-30 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.36 | 0.36 to 0.36 | - | 5.7 s | $0.028 | $0.20 | count-instruction instruction missed: +0/-4 (p=0.062) |
| 2026-11-30 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.36 | 0.36 to 0.36 | - | 3.6 s | $0.019 | $0.22 | count-context context missed: +0/-4 (p=0.062) |
| 2026-11-30 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.15 | 0.00 to 0.33 | - | 4.9 s | $0.018 | $0.23 | reason-instruction instruction caught: +0/-6 (p=0.016) |
| 2026-11-30 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.4 s | $0.014 | $0.25 | reason-context context caught: +0/-6 (p=0.016) |
| 2026-11-30 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.08 | 0.08 to 0.08 | - | 4.6 s | $0.026 | $0.27 | language-instruction instruction caught: +0/-5 (p=0.031) |
| 2026-11-30 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.5 s | $0.021 | $0.29 | language-context context caught: +0/-5 (p=0.031) |
| 2026-11-30 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.77 | 0.75 to 0.81 | - | 4.7 s | $0.063 | $0.36 | best results discarded; below its bar: How many, from none to `limit` 0.55, The language of the reason 0.69 |
| 2026-11-30 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.33 | 0.32 to 0.36 | - | 4.9 s | $0.04 | $0.40 | count-instruction instruction caught: +0/-5 (p=0.031) |
| 2026-11-30 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.21 | 0.18 to 0.23 | - | 3.8 s | $0.029 | $0.43 | count-context context caught: +0/-6 (p=0.016) |
| 2026-11-30 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.79 | 0.78 to 0.81 | - | 5.5 s | $0.062 | $0.49 | print cases; now passing, known failures: lang-08, reason-05; below its bar: How many, from none to `limit` 0.55, The language of the reason 0.85 |
