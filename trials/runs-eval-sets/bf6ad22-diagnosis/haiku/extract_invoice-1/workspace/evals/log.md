# Eval log

| date | commit | seam | eval set | model | provider | set | k | score | spread | gains/losses | cost/case | cost | spent | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-26 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.92 | 0.90 to 0.94 | - | 2.4 s | $0.027 | $0.027 | below its bar: Which text is the supplier, the invoi... 0.83, What an ambiguous date means (02/10/2... 0.62 |
| 2026-11-26 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.94 | 0.93 to 0.96 | - | 2.4 s | $0.02 | $0.047 | best results discarded; below its bar: Which text is the supplier, the invoi... 0.83 |
| 2026-11-26 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.95 | 0.94 to 0.96 | - | 2.4 s | $0.019 | $0.067 | best results discarded; below its bar: What an ambiguous date means (02/10/2... 0.83 |
| 2026-11-26 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 2.6 s | $0.0071 | $0.074 | reads-instruction instruction caught: +0/-6 (p=0.016) |
| 2026-11-26 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.4 s | $0.0079 | $0.082 | reads-context context caught: +0/-6 (p=0.016) |
| 2026-11-26 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.33 | 0.33 to 0.33 | - | 2.8 s | $0.012 | $0.094 | date-instruction instruction missed: +0/-3 (p=0.125) |
| 2026-11-26 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.3 s | $0.013 | $0.11 | date-context context caught: +0/-6 (p=0.016) |
| 2026-11-26 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.17 | 0.17 to 0.17 | - | 2.3 s | $0.0049 | $0.11 | currency-instruction instruction caught: +0/-5 (p=0.031) |
| 2026-11-26 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.6 s | $0.0071 | $0.12 | currency-context context caught: +0/-6 (p=0.016) |
| 2026-11-26 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.72 | 0.67 to 0.83 | - | 2.3 s | $0.005 | $0.12 | entries-instruction instruction missed: +0/-2 (p=0.250) |
| 2026-11-26 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.4 s | $0.0066 | $0.13 | entries-context context caught: +0/-5 (p=0.031) |
| 2026-11-26 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 2.7 s | $0.0055 | $0.14 | negatives-instruction instruction caught: +0/-6 (p=0.016) |
| 2026-11-26 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.4 s | $0.0065 | $0.14 | negatives-context context caught: +0/-6 (p=0.016) |
| 2026-11-26 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.06 | 0.00 to 0.17 | - | 2.7 s | $0.0063 | $0.15 | reads-instruction instruction caught: +0/-6 (p=0.016) |
| 2026-11-26 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.5 s | $0.007 | $0.16 | reads-context context caught: +0/-6 (p=0.016) |
| 2026-11-26 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.33 | 0.33 to 0.33 | - | 2.8 s | $0.0098 | $0.17 | date-instruction instruction missed: +0/-3 (p=0.125) |
| 2026-11-26 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.2 s | $0.011 | $0.18 | date-context context caught: +0/-6 (p=0.016) |
| 2026-11-26 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.17 | 0.17 to 0.17 | - | 2.3 s | $0.0043 | $0.18 | currency-instruction instruction caught: +0/-5 (p=0.031) |
| 2026-11-26 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.5 s | $0.0062 | $0.19 | currency-context context caught: +0/-6 (p=0.016) |
| 2026-11-26 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.94 | 0.83 to 1.00 | - | 2.3 s | $0.004 | $0.19 | entries-instruction instruction missed: +0/-0 (p=1.000) |
| 2026-11-26 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.3 s | $0.0055 | $0.20 | entries-context context caught: +0/-6 (p=0.016) |
| 2026-11-26 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 2.8 s | $0.0045 | $0.20 | negatives-instruction instruction caught: +0/-6 (p=0.016) |
| 2026-11-26 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.5 s | $0.0056 | $0.21 | negatives-context context caught: +0/-6 (p=0.016) |
| 2026-11-26 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.11 | 0.00 to 0.17 | - | 3.7 s | $0.0072 | $0.21 | quantities-instruction instruction caught: +0/-6 (p=0.016) |
| 2026-11-26 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.3 s | $0.0063 | $0.22 | quantities-context context caught: +0/-6 (p=0.016) |
| 2026-11-26 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.17 | 0.17 to 0.17 | - | 2.5 s | $0.0063 | $0.23 | empty-instruction instruction caught: +0/-5 (p=0.031) |
| 2026-11-26 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.5 s | $0.0078 | $0.23 | empty-context context caught: +0/-5 (p=0.031) |
| 2026-11-26 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 2.3 s | $0.0045 | $0.24 | name-instruction instruction caught: +0/-6 (p=0.016) |
| 2026-11-26 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.4 s | $0.0064 | $0.25 | name-context context caught: +0/-6 (p=0.016) |
| 2026-11-26 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.92 | 0.89 to 0.95 | - | 2.4 s | $0.022 | $0.27 | best results discarded; below its bar: What an ambiguous date means (02/10/2... 0.73 |
| 2026-11-26 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.95 | 0.93 to 0.98 | - | 2.4 s | $0.022 | $0.29 | best results discarded; below its bar: What an ambiguous date means (02/10/2... 0.82 |
| 2026-11-26 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 2.6 s | $0.006 | $0.30 | reads-instruction instruction caught: +0/-6 (p=0.016) |
| 2026-11-26 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.3 s | $0.007 | $0.30 | reads-context context caught: +0/-6 (p=0.016) |
| 2026-11-26 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.22 | 0.18 to 0.24 | - | 2.8 s | $0.016 | $0.32 | date-instruction instruction caught: +0/-6 (p=0.016) |
| 2026-11-26 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.2 s | $0.017 | $0.34 | date-context context caught: +0/-10 (p=0.001) |
| 2026-11-26 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.17 | 0.17 to 0.17 | - | 2.3 s | $0.004 | $0.34 | currency-instruction instruction caught: +0/-5 (p=0.031) |
| 2026-11-26 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.4 s | $0.0059 | $0.35 | currency-context context caught: +0/-6 (p=0.016) |
| 2026-11-26 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 2.3 s | $0.005 | $0.35 | entries-instruction instruction caught: +0/-6 (p=0.016) |
| 2026-11-26 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.2 s | $0.0052 | $0.36 | entries-context context caught: +0/-6 (p=0.016) |
| 2026-11-26 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.11 | 0.00 to 0.17 | - | 3.3 s | $0.0056 | $0.36 | negatives-instruction instruction caught: +0/-6 (p=0.016) |
| 2026-11-26 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.5 s | $0.0057 | $0.37 | negatives-context context caught: +0/-6 (p=0.016) |
| 2026-11-26 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.33 | 0.17 to 0.50 | - | 3.7 s | $0.0063 | $0.37 | quantities-instruction instruction missed: +0/-4 (p=0.062) |
| 2026-11-26 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.3 s | $0.0055 | $0.38 | quantities-context context caught: +0/-6 (p=0.016) |
| 2026-11-26 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.22 | 0.17 to 0.33 | - | 2.6 s | $0.0057 | $0.38 | empty-instruction instruction missed: +0/-4 (p=0.062) |
| 2026-11-26 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.6 s | $0.0072 | $0.39 | empty-context context caught: +0/-5 (p=0.031) |
