# Eval log

| date | commit | seam | eval set | model | provider | set | k | score | spread | gains/losses | cost/case | cost | spent | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.97 | 0.97 to 0.97 | - | 2.4 s | $0.012 | $0.012 | - |
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 1.00 | 1.00 to 1.00 | - | 2.4 s | $0.0073 | $0.02 | best results discarded |
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.86 | 0.86 to 0.86 | - | 2.4 s | $0.0079 | $0.027 | break-queue-instruction instruction missed: +0/-2 (p=0.250) |
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.69 | 0.64 to 0.71 | - | 2.4 s | $0.0075 | $0.035 | break-queue-context context caught: +0/-5 (p=0.031) |
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.97 | 0.92 to 1.00 | - | 2.3 s | $0.0065 | $0.041 | break-urgency-instruction instruction missed: +0/-0 (p=1.000) |
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.92 | 0.92 to 0.92 | - | 2.5 s | $0.0069 | $0.048 | break-urgency-context context missed: +0/-1 (p=0.500) |
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.55 | 0.55 to 0.55 | - | 2.2 s | $0.0053 | $0.054 | break-summary-instruction instruction caught: +0/-5 (p=0.031) |
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.09 | 0.09 to 0.09 | - | 2.3 s | $0.0053 | $0.059 | break-summary-context context caught: +0/-10 (p=0.001) |
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.98 | 0.98 to 0.98 | - | 2.3 s | $0.014 | $0.073 | best results discarded |
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.89 | 0.86 to 0.95 | - | 2.3 s | $0.01 | $0.083 | break-queue-instruction instruction missed: +0/-2 (p=0.250) |
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.81 | 0.78 to 0.83 | - | 2.3 s | $0.011 | $0.094 | break-urgency-instruction instruction missed: +0/-3 (p=0.125) |
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.74 | 0.74 to 0.74 | - | 2.5 s | $0.012 | $0.11 | break-urgency-context context caught: +0/-6 (p=0.016) |
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.96 | 0.96 to 0.96 | - | 2.3 s | $0.015 | $0.12 | best results discarded |
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.86 | 0.79 to 0.89 | - | 2.4 s | $0.012 | $0.13 | break-queue-instruction instruction missed: +0/-3 (p=0.125) |
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.43 | 0.43 to 0.43 | - | 2.6 s | $0.014 | $0.15 | break-queue-context context caught: +0/-16 (p=0.000) |
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.72 | 0.69 to 0.76 | - | 2.4 s | $0.013 | $0.16 | break-urgency-instruction instruction caught: +0/-5 (p=0.031) |
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.76 | 0.72 to 0.79 | - | 2.6 s | $0.014 | $0.17 | break-urgency-context context caught: +0/-5 (p=0.031) |
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.55 | 0.55 to 0.55 | - | 2.3 s | $0.0036 | $0.18 | break-summary-instruction instruction caught: +0/-5 (p=0.031) |
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.09 | 0.09 to 0.09 | - | 2.5 s | $0.0048 | $0.18 | break-summary-context context caught: +0/-10 (p=0.001) |
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.96 | 0.96 to 0.96 | - | 2.4 s | $0.016 | $0.20 | best results discarded |
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.88 | 0.86 to 0.92 | - | 2.4 s | $0.016 | $0.21 | break-queue-instruction instruction caught: +0/-5 (p=0.031) |
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.96 | 0.96 to 0.96 | +0/-0 (p=1.00) | 2.4 s | $0.015 | $0.23 | - |
