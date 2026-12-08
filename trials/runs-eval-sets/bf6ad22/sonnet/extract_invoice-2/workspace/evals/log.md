# Eval log

| date | commit | seam | eval set | model | provider | set | k | score | spread | gains/losses | cost/case | cost | spent | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-21 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic | extended | 3 | 1.00 | 1.00 to 1.00 | - | 3.6k tok, 4.4 s | $0.061 | $0.061 | - |
| 2026-11-21 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.30 | 0.30 to 0.30 | - | 3.8k tok, 5.1 s | $0.019 | $0.08 | break-01 instruction caught: +0/-7 (p=0.008) |
| 2026-11-21 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.6k tok, 4.6 s | $0.016 | $0.096 | break-02 context caught: +0/-10 (p=0.001) |
| 2026-11-21 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.22 | 0.22 to 0.22 | - | 3.6k tok, 4.2 s | $0.014 | $0.11 | break-03 instruction caught: +0/-7 (p=0.008) |
| 2026-11-21 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.33 | 0.22 to 0.44 | - | 3.5k tok, 3.8 s | $0.013 | $0.12 | break-04 context caught: +0/-7 (p=0.008) |
| 2026-11-21 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.63 | 0.56 to 0.67 | - | 3.5k tok, 4.2 s | $0.012 | $0.13 | break-05 instruction missed: +0/-4 (p=0.062) |
| 2026-11-21 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.3k tok, 4.0 s | $0.01 | $0.14 | break-06 context caught: +0/-9 (p=0.002) |
| 2026-11-21 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.40 | 0.40 to 0.40 | - | 3.7k tok, 4.5 s | $0.018 | $0.16 | break-07 instruction caught: +0/-6 (p=0.016) |
| 2026-11-21 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.8k tok, 5.7 s | $0.021 | $0.18 | break-08 context caught: +0/-10 (p=0.001) |
| 2026-11-21 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.08 | 0.00 to 0.12 | - | 4.0k tok, 6.2 s | $0.02 | $0.20 | break-09 instruction caught: +0/-7 (p=0.008) |
| 2026-11-21 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.8k tok, 5.7 s | $0.017 | $0.22 | break-10 context caught: +0/-8 (p=0.004) |
| 2026-11-21 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.62 | 0.50 to 0.75 | - | 4.1k tok, 8.6 s | $0.02 | $0.24 | break-11 instruction missed: +0/-4 (p=0.062) |
| 2026-11-21 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.6k tok, 5.0 s | $0.015 | $0.26 | break-12 context caught: +0/-8 (p=0.004) |
| 2026-11-21 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.9k tok, 5.8 s | $0.018 | $0.27 | break-13 instruction caught: +0/-8 (p=0.004) |
| 2026-11-21 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.6k tok, 4.8 s | $0.015 | $0.29 | break-14 context caught: +0/-7 (p=0.008) |
| 2026-11-21 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.4k tok, 3.8 s | $0.0083 | $0.30 | break-15 instruction caught: +0/-8 (p=0.004) |
| 2026-11-21 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.3k tok, 3.7 s | $0.0081 | $0.30 | break-16 context caught: +0/-8 (p=0.004) |
| 2026-11-21 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic | extended | 3 | 1.00 | 0.99 to 1.00 | - | 3.6k tok, 4.4 s | $0.062 | $0.37 | best results discarded |
| 2026-11-21 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.55 | 0.50 to 0.57 | - | 3.5k tok, 4.2 s | $0.018 | $0.38 | break-05 instruction caught: +0/-6 (p=0.016) |
| 2026-11-21 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.46 | 0.38 to 0.54 | - | 4.2k tok, 7.0 s | $0.033 | $0.42 | break-11 instruction caught: +0/-7 (p=0.008) |
| 2026-11-21 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.00 | 0.00 to 0.00 | - | 3.3k tok, 3.8 s | $0.016 | $0.43 | break-06 context caught: +0/-13 (p=0.000) |
| 2026-11-21 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic | extended | 3 | 1.00 | 1.00 to 1.00 | +0/-0 (p=1.00) | 3.6k tok, 4.5 s | $0.06 | $0.49 | now passing, known failures: invoice-b3-04 |
