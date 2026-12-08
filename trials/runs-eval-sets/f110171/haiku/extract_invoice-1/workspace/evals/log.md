# Eval log

| date | commit | seam | eval set | model | provider | set | k | score | spread | gains/losses | cost/case | cost | spent | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-28 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.98 | 0.95 to 1.00 | - | 3.3 s | $0.037 | $0.037 | - |
| 2026-11-28 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.57 | 0.57 to 0.57 | - | 2.8 s | $0.013 | $0.051 | b1-instruction instruction caught: +0/-6 (p=0.016) |
| 2026-11-28 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.57 | 0.57 to 0.57 | - | 2.9 s | $0.013 | $0.064 | b1-context context caught: +0/-6 (p=0.016) |
| 2026-11-28 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.50 | 0.50 to 0.50 | - | 3.9 s | $0.013 | $0.077 | b2-instruction instruction caught: +0/-5 (p=0.031) |
| 2026-11-28 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.17 | 0.10 to 0.20 | - | 4.4 s | $0.014 | $0.092 | b2-context context caught: +0/-6 (p=0.016) |
| 2026-11-28 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.42 | 0.38 to 0.50 | - | 2.7 s | $0.0073 | $0.099 | b3-instruction instruction caught: +0/-5 (p=0.031) |
| 2026-11-28 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.42 | 0.38 to 0.50 | - | 2.7 s | $0.0066 | $0.11 | b3-context context caught: +0/-5 (p=0.031) |
| 2026-11-28 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.94 | 0.83 to 1.00 | - | 2.8 s | $0.0054 | $0.11 | b4-instruction instruction missed: +0/-0 (p=1.000) |
| 2026-11-28 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.6 s | $0.0066 | $0.12 | b4-context context caught: +0/-6 (p=0.016) |
| 2026-11-28 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 5.3 s | $0.01 | $0.13 | b5-instruction instruction caught: +0/-5 (p=0.031) |
| 2026-11-28 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.8 s | $0.0078 | $0.14 | b5-context context caught: +0/-5 (p=0.031) |
| 2026-11-28 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.39 | 0.17 to 0.67 | - | 5.8 s | $0.012 | $0.15 | b6-instruction instruction missed: +0/-4 (p=0.062) |
| 2026-11-28 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 4.6 s | $0.0092 | $0.16 | b6-context context caught: +0/-6 (p=0.016) |
| 2026-11-28 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.3 s | $0.0087 | $0.17 | b7-instruction instruction caught: +0/-6 (p=0.016) |
| 2026-11-28 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.4 s | $0.0086 | $0.17 | b7-context context caught: +0/-5 (p=0.031) |
| 2026-11-28 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.17 | 0.17 to 0.17 | - | 2.5 s | $0.0044 | $0.18 | b8-instruction instruction caught: +0/-5 (p=0.031) |
| 2026-11-28 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 2.9 s | $0.0051 | $0.18 | b8-context context caught: +0/-6 (p=0.016) |
| 2026-11-28 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 1.00 | 1.00 to 1.00 | - | 2.8 s | $0.03 | $0.21 | best results discarded |
| 2026-11-28 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 1.00 | 1.00 to 1.00 | - | 2.4 s | $0.0077 | $0.22 | b4-instruction instruction missed: +0/-0 (p=1.000) |
| 2026-11-28 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.37 | 0.30 to 0.40 | - | 5.7 s | $0.018 | $0.24 | b6-instruction instruction caught: +0/-6 (p=0.016) |
| 2026-11-28 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.45 | 0.45 to 0.45 | - | 3.0 s | $0.0086 | $0.25 | b4-context context caught: +0/-6 (p=0.016) |
| 2026-11-28 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 4.5 s | $0.014 | $0.26 | b6-context context caught: +0/-10 (p=0.001) |
| 2026-11-28 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.92 | 0.88 to 0.94 | - | 2.6 s | $0.012 | $0.27 | b4-instruction instruction missed: +0/-1 (p=0.500) |
| 2026-11-28 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 1.00 | 1.00 to 1.00 | - | 2.8 s | $0.03 | $0.30 | best results discarded |
