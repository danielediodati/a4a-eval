# Eval log

| date | commit | seam | eval set | model | provider | set | k | score | spread | gains/losses | cost/case | cost | spent | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.98 | 0.97 to 1.00 | - | 3.2 s | $0.021 | $0.021 | - |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.67 | 0.54 to 0.77 | - | 3.8 s | $0.016 | $0.037 | queue-instruction instruction caught: +0/-5 (p=0.031) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.23 | 0.23 to 0.23 | - | 3.7 s | $0.015 | $0.052 | queue-context context caught: +0/-10 (p=0.001) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.79 | 0.77 to 0.85 | - | 3.7 s | $0.015 | $0.067 | urgency-instruction instruction missed: +0/-2 (p=0.250) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.38 | 0.38 to 0.38 | - | 3.9 s | $0.015 | $0.082 | urgency-context context caught: +0/-7 (p=0.008) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.61 | 0.58 to 0.67 | - | 3.8 s | $0.014 | $0.095 | summary-instruction instruction missed: +0/-3 (p=0.125) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.17 | 0.17 to 0.17 | - | 3.9 s | $0.014 | $0.11 | summary-context context caught: +0/-9 (p=0.002) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 1.00 | 1.00 to 1.00 | - | 3.6 s | $0.026 | $0.13 | best results discarded |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.69 | 0.69 to 0.69 | - | 3.6 s | $0.016 | $0.15 | queue-instruction instruction caught: +0/-5 (p=0.031) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.23 | 0.23 to 0.23 | - | 3.9 s | $0.015 | $0.17 | queue-context context caught: +0/-10 (p=0.001) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.63 | 0.59 to 0.71 | - | 3.8 s | $0.02 | $0.19 | urgency-instruction instruction caught: +0/-6 (p=0.016) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.45 | 0.41 to 0.47 | - | 4.0 s | $0.02 | $0.21 | urgency-context context caught: +0/-9 (p=0.002) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.62 | 0.56 to 0.69 | - | 3.6 s | $0.018 | $0.22 | summary-instruction instruction caught: +0/-6 (p=0.016) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.12 | 0.12 to 0.12 | - | 3.9 s | $0.018 | $0.24 | summary-context context caught: +0/-13 (p=0.000) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.99 | 0.98 to 1.00 | +0/-0 (p=1.00) | 3.6 s | $0.025 | $0.27 | print cases |
