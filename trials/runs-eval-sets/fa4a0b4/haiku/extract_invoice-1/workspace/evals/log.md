# Eval log

| date | commit | seam | eval set | model | provider | set | k | score | spread | gains/losses | cost/case | cost | spent | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic (claude CLI) | extended | 3 | 0.92 | 0.92 to 0.92 | - | 5.1 s | $0.025 | $0.025 | command run; below its bar: What an ambiguous date means 0.67, Which entries are lines 0.67 |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic (claude CLI) | extended | 3 | 0.99 | 0.98 to 1.00 | - | 5.3 s | $0.018 | $0.043 | command run; best results discarded |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic (claude CLI) | break | 3 | 0.67 | 0.67 to 0.67 | - | 3.5 s | $0.0048 | $0.048 | ident-ins instruction missed: +0/-2 (p=0.250) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic (claude CLI) | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.9 s | $0.0048 | $0.052 | ident-ctx context caught: +0/-6 (p=0.016) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic (claude CLI) | break | 3 | 0.00 | 0.00 to 0.00 | - | 4.3 s | $0.0055 | $0.058 | date-ins instruction caught: +0/-6 (p=0.016) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic (claude CLI) | break | 3 | 0.83 | 0.67 to 1.00 | - | 2.9 s | $0.0049 | $0.063 | date-ctx context missed: +0/-1 (p=0.500) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic (claude CLI) | break | 3 | 0.17 | 0.17 to 0.17 | - | 5.2 s | $0.0041 | $0.067 | currency-ins instruction caught: +0/-5 (p=0.031) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic (claude CLI) | break | 3 | 0.67 | 0.67 to 0.67 | - | 4.5 s | $0.0048 | $0.072 | currency-ctx context missed: +0/-2 (p=0.250) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic (claude CLI) | break | 3 | 0.50 | 0.50 to 0.50 | - | 3.6 s | $0.006 | $0.078 | lines-ins instruction missed: +0/-3 (p=0.125) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic (claude CLI) | break | 3 | 0.33 | 0.33 to 0.33 | - | 4.7 s | $0.0045 | $0.082 | lines-ctx context missed: +0/-4 (p=0.062) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic (claude CLI) | break | 3 | 0.17 | 0.17 to 0.17 | - | 5.6 s | $0.0073 | $0.089 | sign-ins instruction caught: +0/-5 (p=0.031) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic (claude CLI) | break | 3 | 0.17 | 0.17 to 0.17 | - | 5.2 s | $0.0061 | $0.095 | sign-ctx context caught: +0/-5 (p=0.031) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic (claude CLI) | break | 3 | 0.67 | 0.50 to 0.83 | - | 7.3 s | $0.0095 | $0.10 | qty-ins instruction missed: +0/-2 (p=0.250) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic (claude CLI) | break | 3 | 0.33 | 0.33 to 0.33 | - | 4.2 s | $0.0038 | $0.11 | qty-ctx context missed: +0/-4 (p=0.062) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic (claude CLI) | break | 3 | 1.00 | 1.00 to 1.00 | - | 5.1 s | $0.0041 | $0.11 | name-ins instruction missed: +0/-0 (p=1.000) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic (claude CLI) | break | 3 | 0.17 | 0.17 to 0.17 | - | 5.6 s | $0.004 | $0.12 | name-ctx context caught: +0/-5 (p=0.031) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic (claude CLI) | break | 3 | 1.00 | 1.00 to 1.00 | - | 6.9 s | $0.011 | $0.13 | blank-ins instruction missed: +0/-0 (p=1.000) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic (claude CLI) | break | 3 | 0.00 | 0.00 to 0.00 | - | 5.2 s | $0.006 | $0.13 | blank-ctx context caught: +0/-6 (p=0.016) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic (claude CLI) | break | 3 | 0.40 | 0.40 to 0.40 | - | 2.9 s | $0.0073 | $0.14 | ident-ins instruction caught: +0/-5 (p=0.031) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic (claude CLI) | break | 3 | 0.10 | 0.10 to 0.10 | - | 3.1 s | $0.0073 | $0.15 | ident-ctx context caught: +0/-8 (p=0.004) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic (claude CLI) | break | 3 | 0.00 | 0.00 to 0.00 | - | 2.8 s | $0.011 | $0.16 | date-ins instruction caught: +0/-6 (p=0.016) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic (claude CLI) | break | 3 | 0.48 | 0.36 to 0.55 | - | 3.4 s | $0.012 | $0.17 | date-ctx context missed: +0/-0 (p=1.000) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic (claude CLI) | break | 3 | 0.20 | 0.20 to 0.20 | - | 2.2 s | $0.0065 | $0.18 | currency-ins instruction caught: +0/-8 (p=0.004) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic (claude CLI) | break | 3 | 0.40 | 0.40 to 0.40 | - | 2.7 s | $0.0069 | $0.18 | currency-ctx context caught: +0/-6 (p=0.016) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic (claude CLI) | break | 3 | 0.48 | 0.44 to 0.56 | - | 2.7 s | $0.0078 | $0.19 | lines-ins instruction caught: +0/-6 (p=0.016) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic (claude CLI) | break | 3 | 0.22 | 0.22 to 0.22 | - | 2.4 s | $0.0061 | $0.20 | lines-ctx context caught: +0/-7 (p=0.008) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic (claude CLI) | break | 3 | 0.17 | 0.17 to 0.17 | - | 3.8 s | $0.0069 | $0.20 | sign-ins instruction caught: +0/-5 (p=0.031) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic (claude CLI) | break | 3 | 0.17 | 0.17 to 0.17 | - | 3.3 s | $0.0052 | $0.21 | sign-ctx context caught: +0/-5 (p=0.031) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic (claude CLI) | break | 3 | 0.73 | 0.60 to 0.90 | - | 5.1 s | $0.015 | $0.23 | qty-ins instruction missed: +0/-2 (p=0.250) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic (claude CLI) | break | 3 | 0.40 | 0.40 to 0.40 | - | 2.4 s | $0.0058 | $0.23 | qty-ctx context caught: +0/-6 (p=0.016) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic (claude CLI) | break | 3 | 0.55 | 0.55 to 0.55 | - | 2.3 s | $0.0072 | $0.24 | name-ins instruction missed: +0/-3 (p=0.125) |
| 2026-11-19 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic (claude CLI) | break | 3 | 0.55 | 0.55 to 0.55 | - | 2.6 s | $0.0068 | $0.25 | name-ctx context missed: +2/-5 (p=0.227) |
