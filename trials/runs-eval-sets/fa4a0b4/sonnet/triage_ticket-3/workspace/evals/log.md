# Eval log

| date | commit | seam | eval set | model | provider | set | k | score | spread | gains/losses | cost/case | cost | spent | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-19 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.99 | 0.97 to 1.00 | - | 0.1k tok, 2.5 s | $0.017 | $0.017 | - |
| 2026-11-19 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.97 | 0.92 to 1.00 | - | 0.1k tok, 2.3 s | $0.012 | $0.028 | break-queue-instruction instruction missed: +0/-0 (p=1.000) |
| 2026-11-19 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.41 | 0.38 to 0.46 | - | 0.1k tok, 2.5 s | $0.013 | $0.041 | break-queue-context context caught: +0/-8 (p=0.004) |
| 2026-11-19 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.92 | 0.92 to 0.92 | - | 0.1k tok, 2.2 s | $0.011 | $0.052 | break-urgency-instruction instruction missed: +0/-1 (p=0.500) |
| 2026-11-19 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.72 | 0.67 to 0.75 | - | 0.1k tok, 2.6 s | $0.012 | $0.064 | break-urgency-context context missed: +0/-3 (p=0.125) |
| 2026-11-19 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.70 | 0.67 to 0.78 | - | 0.0k tok, 2.2 s | $0.0079 | $0.072 | break-summary-instruction instruction missed: +1/-3 (p=0.312) |
| 2026-11-19 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.04 | 0.00 to 0.11 | - | 0.1k tok, 2.4 s | $0.0079 | $0.08 | break-summary-context context caught: +0/-8 (p=0.004) |
| 2026-11-19 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.95 | 0.91 to 0.98 | - | 0.1k tok, 2.2 s | $0.026 | $0.11 | best results discarded |
| 2026-11-19 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.97 | 0.97 to 0.98 | - | 0.1k tok, 2.2 s | $0.025 | $0.13 | best results discarded |
| 2026-11-19 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.93 | 0.85 to 1.00 | - | 0.1k tok, 2.3 s | $0.017 | $0.15 | break-queue-instruction instruction missed: +0/-1 (p=0.500) |
| 2026-11-19 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.27 | 0.25 to 0.30 | - | 0.1k tok, 2.4 s | $0.018 | $0.17 | break-queue-context context caught: +0/-15 (p=0.000) |
| 2026-11-19 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.86 | 0.83 to 0.87 | - | 0.1k tok, 2.2 s | $0.021 | $0.19 | break-urgency-instruction instruction missed: +0/-3 (p=0.125) |
| 2026-11-19 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.49 | 0.48 to 0.52 | - | 0.1k tok, 3.0 s | $0.023 | $0.21 | break-urgency-context context caught: +0/-11 (p=0.000) |
| 2026-11-19 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.58 | 0.53 to 0.60 | - | 0.0k tok, 2.1 s | $0.012 | $0.22 | break-summary-instruction instruction caught: +0/-6 (p=0.016) |
| 2026-11-19 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.02 | 0.00 to 0.07 | - | 0.1k tok, 2.2 s | $0.013 | $0.24 | break-summary-context context caught: +0/-14 (p=0.000) |
| 2026-11-19 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.97 | 0.96 to 0.99 | - | 0.1k tok, 2.2 s | $0.032 | $0.27 | best results discarded |
| 2026-11-19 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.98 | 0.96 to 1.00 | - | 0.1k tok, 2.1 s | $0.024 | $0.29 | break-queue-instruction instruction missed: +0/-0 (p=1.000) |
| 2026-11-19 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.78 | 0.77 to 0.80 | - | 0.1k tok, 2.1 s | $0.026 | $0.32 | break-urgency-instruction instruction caught: +0/-5 (p=0.031) |
| 2026-11-19 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.21 | 0.21 to 0.21 | - | 0.1k tok, 2.2 s | $0.026 | $0.34 | break-queue-instruction instruction caught: +0/-22 (p=0.000) |
| 2026-11-19 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.20 | 0.18 to 0.21 | - | 0.1k tok, 2.2 s | $0.024 | $0.37 | break-queue-instruction instruction caught: +0/-22 (p=0.000) |
| 2026-11-19 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.20 | 0.18 to 0.21 | - | 0.1k tok, 2.5 s | $0.026 | $0.39 | break-queue-context context caught: +0/-23 (p=0.000) |
| 2026-11-19 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.78 | 0.77 to 0.80 | - | 0.1k tok, 2.6 s | $0.027 | $0.42 | break-urgency-instruction instruction caught: +0/-5 (p=0.031) |
| 2026-11-19 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.44 | 0.43 to 0.47 | - | 0.1k tok, 2.6 s | $0.03 | $0.45 | break-urgency-context context caught: +1/-16 (p=0.000) |
| 2026-11-19 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.51 | 0.47 to 0.53 | - | 0.0k tok, 2.1 s | $0.012 | $0.46 | break-summary-instruction instruction caught: +0/-8 (p=0.004) |
| 2026-11-19 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.04 | 0.00 to 0.07 | - | 0.1k tok, 2.3 s | $0.013 | $0.47 | break-summary-context context caught: +0/-14 (p=0.000) |
| 2026-11-19 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.96 | 0.96 to 0.97 | +0/-1 (p=1.00) | 0.1k tok, 2.1 s | $0.031 | $0.51 | losses: urgency-14 |
