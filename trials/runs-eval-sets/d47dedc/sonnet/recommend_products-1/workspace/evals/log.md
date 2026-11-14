# Eval log

| date | commit | seam | eval set | model | provider | set | k | score | spread | gains/losses | cost/case | cost | spent | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-14 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.83 | 0.82 to 0.84 | - | 4.6k tok, 4.1 s | $0.058 | $0.058 | first run, seam as is; below its bar: How many, from none to limit 0.50, The language of the reason 0.67 |
| 2026-11-14 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.37 | 0.33 to 0.44 | - | 5.2k tok, 6.3 s | $0.029 | $0.087 | break-suit caught: +0/-7 (p=0.008) |
| 2026-11-14 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.52 | 0.44 to 0.56 | - | 4.6k tok, 4.1 s | $0.021 | $0.11 | break-order missed: +0/-3 (p=0.125) |
| 2026-11-14 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.30 | 0.30 to 0.30 | - | 4.7k tok, 4.4 s | $0.024 | $0.13 | break-count missed: +0/-3 (p=0.125) |
| 2026-11-14 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.67 | 0.50 to 0.75 | - | 4.5k tok, 3.7 s | $0.016 | $0.15 | break-reason missed: +0/-3 (p=0.125) |
| 2026-11-14 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.11 | 0.11 to 0.11 | - | 4.6k tok, 3.8 s | $0.021 | $0.17 | break-language caught: +0/-7 (p=0.008) |
| 2026-11-14 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.76 | 0.72 to 0.82 | - | 4.6k tok, 3.9 s | $0.071 | $0.24 | first run with added cases on order, count, reason; best results discarded; below its bar: How many, from none to limit 0.06, The language of the reason 0.78 |
| 2026-11-14 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.33 | 0.33 to 0.33 | - | 5.1k tok, 6.1 s | $0.026 | $0.27 | break-suit caught: +0/-6 (p=0.016) |
| 2026-11-14 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.52 | 0.44 to 0.62 | - | 4.7k tok, 4.2 s | $0.035 | $0.30 | break-order caught: +0/-8 (p=0.004) |
| 2026-11-14 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.44 | 0.42 to 0.50 | - | 4.3k tok, 2.9 s | $0.048 | $0.35 | break-count missed: +6/-10 (p=0.227) |
| 2026-11-14 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.58 | 0.53 to 0.60 | - | 4.6k tok, 3.9 s | $0.029 | $0.38 | break-reason missed: +1/-6 (p=0.062) |
| 2026-11-14 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.11 | 0.11 to 0.11 | - | 4.5k tok, 4.3 s | $0.018 | $0.40 | break-language caught: +0/-6 (p=0.016) |
| 2026-11-14 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.28 | 0.28 to 0.28 | - | 4.8k tok, 4.8 s | $0.081 | $0.48 | break-count caught: +0/-14 (p=0.000) |
| 2026-11-14 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.52 | 0.45 to 0.59 | - | 4.5k tok, 3.8 s | $0.044 | $0.52 | break-reason caught: +0/-10 (p=0.001) |
| 2026-11-14 | nogit | recommend_products | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.80 | 0.78 to 0.81 | - | 4.6k tok, 4.0 s | $0.085 | $0.61 | final run of the finished set; best results discarded; below its bar: How many, from none to limit 0.38, The language of the reason 0.67 |
