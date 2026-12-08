# Eval log

| date | commit | seam | eval set | model | provider | set | k | score | spread | gains/losses | cost/case | cost | spent | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.88 | 0.86 to 0.90 | - | 4.3 s | $0.053 | $0.053 | below its bar: Negative amounts, for discounts and c... 0.71 |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.91 | 0.91 to 0.91 | - | 4.3 s | $0.046 | $0.099 | best results discarded; below its bar: Which entries are lines 0.71, Negative amounts, for discounts and c... 0.71 |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.38 | 0.14 to 0.57 | - | 5.2 s | $0.011 | $0.11 | break-A-instr instruction missed: +0/-3 (p=0.125) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 5.3 s | $0.012 | $0.12 | break-A-ctx context caught: +0/-6 (p=0.016) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.44 | 0.44 to 0.44 | - | 7.7 s | $0.024 | $0.15 | break-B-instr instruction caught: +0/-9 (p=0.002) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 7.4 s | $0.027 | $0.17 | break-B-ctx context caught: +0/-16 (p=0.000) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.67 | 0.64 to 0.73 | - | 8.1 s | $0.013 | $0.19 | break-C-instr instruction missed: +0/-4 (p=0.062) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 5.0 s | $0.014 | $0.20 | break-C-ctx context caught: +0/-11 (p=0.000) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.76 | 0.71 to 0.86 | - | 4.1 s | $0.011 | $0.21 | break-D-instr instruction missed: +0/-0 (p=1.000) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.7 s | $0.011 | $0.22 | break-D-ctx context caught: +0/-5 (p=0.031) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 4.0 s | $0.013 | $0.24 | break-E-instr instruction caught: +0/-5 (p=0.031) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.9 s | $0.012 | $0.25 | break-E-ctx context caught: +0/-5 (p=0.031) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.43 | 0.29 to 0.57 | - | 6.0 s | $0.015 | $0.26 | break-F-instr instruction missed: +0/-4 (p=0.062) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.3 s | $0.012 | $0.28 | break-G-instr instruction caught: +0/-5 (p=0.031) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 5.5 s | $0.0079 | $0.28 | break-H-instr instruction caught: +0/-7 (p=0.008) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 5.7 s | $0.0073 | $0.29 | break-H-ctx context caught: +0/-7 (p=0.008) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.91 | 0.90 to 0.91 | - | 5.6 s | $0.063 | $0.35 | best results discarded; below its bar: Which entries are lines 0.83, Negative amounts, for discounts and c... 0.67, An empty line description 0.67 |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.33 | 0.27 to 0.36 | - | 6.0 s | $0.018 | $0.37 | break-A-instr instruction caught: +0/-6 (p=0.016) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 6.0 s | $0.019 | $0.39 | break-A-ctx context caught: +0/-10 (p=0.001) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.44 | 0.44 to 0.44 | - | 5.5 s | $0.022 | $0.41 | break-B-instr instruction caught: +0/-9 (p=0.002) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 6.5 s | $0.027 | $0.44 | break-B-ctx context caught: +0/-16 (p=0.000) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.50 | 0.50 to 0.50 | - | 5.4 s | $0.02 | $0.46 | break-C-instr instruction caught: +0/-8 (p=0.004) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 5.9 s | $0.019 | $0.48 | break-C-ctx context caught: +0/-16 (p=0.000) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.81 | 0.75 to 0.83 | - | 5.8 s | $0.019 | $0.50 | break-D-instr instruction missed: +0/-1 (p=0.500) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.25 | 0.25 to 0.25 | - | 6.4 s | $0.018 | $0.52 | break-D-ctx context caught: +0/-7 (p=0.008) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 5.7 s | $0.015 | $0.53 | break-E-instr instruction caught: +0/-6 (p=0.016) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 4.5 s | $0.014 | $0.54 | break-E-ctx context caught: +0/-6 (p=0.016) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.42 | 0.42 to 0.42 | - | 6.5 s | $0.026 | $0.57 | break-F-instr instruction caught: +0/-6 (p=0.016) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.9 s | $0.015 | $0.59 | break-G-instr instruction caught: +0/-6 (p=0.016) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.10 | 0.00 to 0.14 | - | 3.8 s | $0.0073 | $0.59 | break-H-instr instruction caught: +0/-6 (p=0.016) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.0 s | $0.0068 | $0.60 | break-H-ctx context caught: +0/-7 (p=0.008) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.91 | 0.90 to 0.93 | - | 3.0 s | $0.065 | $0.67 | best results discarded; below its bar: Negative amounts, for discounts and c... 0.67, An empty line description 0.67 |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.70 | 0.61 to 0.83 | - | 3.2 s | $0.027 | $0.69 | break-D-instr instruction caught: +0/-5 (p=0.031) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.39 | 0.39 to 0.39 | - | 4.3 s | $0.027 | $0.72 | break-D-ctx context caught: +0/-10 (p=0.001) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.90 | 0.90 to 0.91 | - | 4.9 s | $0.065 | $0.79 | cases command; now passing, known failures: inv-G06; below its bar: Negative amounts, for discounts and c... 0.67, An empty line description 0.67 |
