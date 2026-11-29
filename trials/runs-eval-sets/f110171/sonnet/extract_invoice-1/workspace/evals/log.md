# Eval log

| date | commit | seam | eval set | model | provider | set | k | score | spread | gains/losses | cost/case | cost | spent | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-27 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.75 | 0.74 to 0.76 | - | 3.3 s | $0.054 | $0.054 | below its bar: Which entries are lines 0.14, Negative amounts, for discounts and c... 0.29 |
| 2026-11-27 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.83 | 0.79 to 0.86 | - | 3.4 s | $0.055 | $0.11 | now passing, known failures: cur-03, neg-05, empty-01, empty-04, empty-07; below its bar: Which entries are lines 0.29, Negative amounts, for discounts and c... 0.43 |
| 2026-11-27 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.80 | 0.78 to 0.84 | - | 3.5 s | $0.069 | $0.18 | best results discarded; below its bar: Which entries are lines 0.50, Negative amounts, for discounts and c... 0.58, Non-integer quantities 0.71 |
| 2026-11-27 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.33 | 0.29 to 0.43 | - | 3.6 s | $0.013 | $0.19 | read-i instruction caught: +0/-5 (p=0.031) |
| 2026-11-27 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.14 | 0.14 to 0.14 | - | 3.4 s | $0.012 | $0.20 | read-c context caught: +0/-5 (p=0.031) |
| 2026-11-27 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.50 | 0.50 to 0.50 | - | 3.6 s | $0.016 | $0.22 | date-i instruction missed: +0/-4 (p=0.062) |
| 2026-11-27 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.9 s | $0.017 | $0.24 | date-c context caught: +0/-8 (p=0.004) |
| 2026-11-27 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.25 | 0.25 to 0.25 | - | 3.3 s | $0.014 | $0.25 | cur-i instruction caught: +0/-6 (p=0.016) |
| 2026-11-27 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.2 s | $0.013 | $0.26 | cur-c context caught: +0/-8 (p=0.004) |
| 2026-11-27 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.31 | 0.25 to 0.33 | - | 4.5 s | $0.025 | $0.29 | lines-i instruction missed: +0/-2 (p=0.250) |
| 2026-11-27 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.17 | 0.08 to 0.25 | - | 3.6 s | $0.026 | $0.31 | lines-c context caught: +0/-5 (p=0.031) |
| 2026-11-27 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.08 | 0.08 to 0.08 | - | 4.1 s | $0.028 | $0.34 | neg-i instruction caught: +0/-5 (p=0.031) |
| 2026-11-27 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.28 | 0.17 to 0.42 | - | 4.3 s | $0.029 | $0.37 | neg-c context missed: +0/-3 (p=0.125) |
| 2026-11-27 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.43 | 0.43 to 0.43 | - | 5.4 s | $0.018 | $0.39 | qty-i instruction missed: +0/-3 (p=0.125) |
| 2026-11-27 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.71 | 0.57 to 0.86 | - | 4.7 s | $0.015 | $0.40 | qty-c context missed: +0/-1 (p=0.500) |
| 2026-11-27 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.9 s | $0.026 | $0.43 | empty-i instruction caught: +0/-6 (p=0.016) |
| 2026-11-27 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.9 s | $0.025 | $0.45 | empty-c context caught: +0/-6 (p=0.016) |
| 2026-11-27 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.57 | 0.57 to 0.57 | - | 3.2 s | $0.012 | $0.47 | name-i instruction missed: +0/-3 (p=0.125) |
| 2026-11-27 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.0 s | $0.011 | $0.48 | name-c context caught: +0/-7 (p=0.008) |
| 2026-11-27 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.84 | 0.81 to 0.86 | - | 4.0 s | $0.086 | $0.56 | best results discarded; below its bar: Which entries are lines 0.69, Negative amounts, for discounts and c... 0.60, Non-integer quantities 0.82 |
| 2026-11-27 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.33 | 0.29 to 0.43 | - | 4.5 s | $0.012 | $0.57 | read-i instruction missed: +0/-4 (p=0.062) |
| 2026-11-27 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.19 | 0.14 to 0.29 | - | 3.6 s | $0.012 | $0.59 | read-c context caught: +0/-5 (p=0.031) |
| 2026-11-27 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.36 | 0.36 to 0.36 | - | 4.6 s | $0.022 | $0.61 | date-i instruction caught: +0/-7 (p=0.008) |
| 2026-11-27 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 4.8 s | $0.023 | $0.63 | date-c context caught: +0/-11 (p=0.000) |
| 2026-11-27 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.25 | 0.25 to 0.25 | - | 3.6 s | $0.014 | $0.64 | cur-i instruction caught: +0/-6 (p=0.016) |
| 2026-11-27 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.6 s | $0.014 | $0.66 | cur-c context caught: +0/-8 (p=0.004) |
| 2026-11-27 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.31 | 0.31 to 0.31 | - | 4.5 s | $0.034 | $0.69 | lines-i instruction missed: +0/-4 (p=0.062) |
| 2026-11-27 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.33 | 0.31 to 0.38 | - | 4.5 s | $0.034 | $0.73 | lines-c context caught: +0/-5 (p=0.031) |
| 2026-11-27 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.07 | 0.07 to 0.07 | - | 5.3 s | $0.034 | $0.76 | neg-i instruction caught: +0/-8 (p=0.004) |
| 2026-11-27 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.29 | 0.20 to 0.40 | - | 5.3 s | $0.037 | $0.80 | neg-c context caught: +0/-6 (p=0.016) |
| 2026-11-27 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.24 | 0.09 to 0.45 | - | 5.9 s | $0.029 | $0.83 | qty-i instruction missed: +0/-4 (p=0.062) |
| 2026-11-27 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.33 | 0.27 to 0.36 | - | 4.9 s | $0.025 | $0.85 | qty-c context missed: +0/-4 (p=0.062) |
| 2026-11-27 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 5.0 s | $0.027 | $0.88 | empty-i instruction caught: +0/-6 (p=0.016) |
| 2026-11-27 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 5.0 s | $0.025 | $0.90 | empty-c context caught: +0/-5 (p=0.031) |
| 2026-11-27 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.36 | 0.36 to 0.36 | - | 4.1 s | $0.017 | $0.92 | name-i instruction caught: +0/-7 (p=0.008) |
| 2026-11-27 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.6 s | $0.016 | $0.94 | name-c context caught: +0/-11 (p=0.000) |
