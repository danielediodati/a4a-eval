# Eval log

| date | commit | seam | eval set | model | provider | set | k | score | spread | gains/losses | cost/case | cost | spent | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.99 | 0.97 to 1.00 | - | 2.7 s | $0.032 | $0.032 | - |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 4.9 s | $0.0087 | $0.04 | break-01 instruction caught: +0/-7 (p=0.008) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.22 | 0.22 to 0.22 | - | 4.2 s | $0.0069 | $0.047 | break-02 instruction caught: +0/-7 (p=0.008) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.62 | 0.62 to 0.62 | - | 4.8 s | $0.0055 | $0.053 | break-03 instruction missed: +0/-3 (p=0.125) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 5.1 s | $0.0078 | $0.061 | break-04 instruction caught: +0/-7 (p=0.008) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 5.5 s | $0.0082 | $0.069 | break-05 instruction caught: +0/-7 (p=0.008) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.33 | 0.29 to 0.43 | - | 6.2 s | $0.011 | $0.08 | break-06 instruction caught: +0/-5 (p=0.031) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 5.0 s | $0.0097 | $0.09 | break-07 instruction caught: +0/-7 (p=0.008) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 4.5 s | $0.0054 | $0.095 | break-08 instruction caught: +0/-8 (p=0.004) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.99 | 0.98 to 1.00 | - | 4.9 s | $0.024 | $0.12 | best results discarded; below its bar: Negative amounts, for discounts and c... 0.86 |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 7.3 s | $0.0067 | $0.13 | break-01 instruction caught: +0/-7 (p=0.008) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.22 | 0.22 to 0.22 | - | 7.7 s | $0.0055 | $0.13 | break-02 instruction caught: +0/-7 (p=0.008) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.36 | 0.31 to 0.38 | - | 6.1 s | $0.0079 | $0.14 | break-03 instruction caught: +0/-8 (p=0.004) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.5 s | $0.0062 | $0.15 | break-04 instruction caught: +0/-6 (p=0.016) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 4.1 s | $0.007 | $0.15 | break-05 instruction caught: +0/-6 (p=0.016) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.43 | 0.14 to 0.71 | - | 5.7 s | $0.011 | $0.16 | break-06 instruction missed: +0/-4 (p=0.062) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.9 s | $0.0084 | $0.17 | break-07 instruction caught: +0/-7 (p=0.008) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.0 s | $0.0041 | $0.18 | break-08 instruction caught: +0/-8 (p=0.004) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.96 | 0.96 to 0.97 | - | 5.5 s | $0.025 | $0.20 | best results discarded |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.39 | 0.27 to 0.45 | - | 7.8 s | $0.017 | $0.22 | break-06 instruction caught: +0/-5 (p=0.031) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.97 | 0.96 to 0.99 | - | 5.7 s | $0.025 | $0.24 | best results discarded |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.33 | 0.21 to 0.43 | - | 7.7 s | $0.022 | $0.26 | break-06 instruction caught: +0/-9 (p=0.002) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.98 | 0.96 to 0.99 | +0/-0 (p=1.00) | 6.1 s | $0.025 | $0.29 | pass_fail command; now passing, known failures: lines-02 |
