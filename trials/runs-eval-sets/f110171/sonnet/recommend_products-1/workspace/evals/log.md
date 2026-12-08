# Eval log

| date | commit | seam | eval set | model | provider | set | k | score | spread | gains/losses | cost/case | cost | spent | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-28 | nogit | recommend_products | calibration.jsonl | claude-sonnet-5-5 | claude-cli | calibration | 1 | 1.00 | - | - | - | - | - | pass/fail agreement: Every reason says how that product meets 1.00/1.00 |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.75 | 0.74 to 0.77 | - | 1.3k tok, 4.6 s | $0.042 | $0.042 | below its bar: Which products suit the search 0.67, How many, from none to `limit` 0.69, What each reason says 0.55, The language of the reason 0.83 |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.76 | 0.73 to 0.78 | - | 1.3k tok, 4.5 s | $0.043 | $0.085 | best results discarded; below its bar: Which products suit the search 0.83, How many, from none to `limit` 0.69, What each reason says 0.65, The language of the reason 0.75 |
| 2026-11-28 | nogit | recommend_products | calibration.jsonl | claude-sonnet-5-5 | claude-cli | calibration | 1 | 0.94 | - | - | - | - | - | pass/fail agreement: Every reason says how that product meets 1.00/0.94 |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.73 | 0.72 to 0.74 | - | 1.3k tok, 4.4 s | $0.049 | $0.13 | best results discarded; below its bar: Which products suit the search 0.53, How many, from none to `limit` 0.68, What each reason says 0.76, The language of the reason 0.83 |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.35 | 0.29 to 0.41 | - | 1.6k tok, 5.6 s | $0.032 | $0.17 | break-suit-instr instruction missed: +0/-1 (p=0.500) |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 1.5k tok, 5.6 s | $0.029 | $0.19 | break-suit-ctx context caught: +0/-7 (p=0.008) |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.08 | 0.08 to 0.08 | - | 1.2k tok, 4.1 s | $0.018 | $0.21 | break-order-instr instruction caught: +0/-10 (p=0.001) |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.44 | 0.38 to 0.46 | - | 1.3k tok, 4.5 s | $0.019 | $0.23 | break-order-ctx context caught: +0/-5 (p=0.031) |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.07 | 0.05 to 0.11 | - | 1.6k tok, 5.5 s | $0.032 | $0.26 | break-count-instr instruction caught: +0/-10 (p=0.001) |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.05 | 0.05 to 0.05 | - | 1.4k tok, 5.3 s | $0.03 | $0.29 | break-count-ctx context caught: +0/-9 (p=0.002) |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.08 | 0.08 to 0.08 | - | 1.3k tok, 4.1 s | $0.018 | $0.31 | break-lang-instr instruction caught: +0/-7 (p=0.008) |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.06 | 0.00 to 0.08 | - | 1.4k tok, 4.8 s | $0.021 | $0.33 | break-lang-ctx context caught: +0/-8 (p=0.004) |
| 2026-11-28 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 1 | 0.06 | 0.06 to 0.06 | - | 1.4k tok, 4.5 s | $0.01 | $0.34 | break-reason-instr instruction caught: +0/-8 (p=0.004) |
