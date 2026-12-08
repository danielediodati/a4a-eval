# Eval log

| date | commit | seam | eval set | model | provider | set | k | score | spread | gains/losses | cost/case | cost | spent | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | extended | 3 | 0.95 | 0.93 to 0.98 | - | 3.0 s | $0.021 | $0.021 | - |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.79 | 0.71 to 0.86 | - | 3.0 s | $0.013 | $0.034 | break-queue-instruction instruction missed: +0/-2 (p=0.250) |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.45 | 0.43 to 0.50 | - | 3.7 s | $0.014 | $0.047 | break-queue-context context caught: +0/-7 (p=0.008) |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.73 | 0.69 to 0.81 | - | 3.4 s | $0.016 | $0.063 | break-urgency-instruction instruction caught: +0/-5 (p=0.031) |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.81 | 0.81 to 0.81 | - | 3.3 s | $0.014 | $0.078 | break-urgency-context context missed: +0/-2 (p=0.250) |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.83 | 0.71 to 0.93 | - | 3.4 s | $0.013 | $0.09 | break-summary-instruction instruction missed: +0/-3 (p=0.125) |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.71 | 0.71 to 0.71 | - | 3.6 s | $0.013 | $0.10 | break-summary-context context missed: +0/-3 (p=0.125) |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | extended | 3 | 0.93 | 0.93 to 0.94 | - | 2.7 s | $0.031 | $0.13 | best results discarded |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.84 | 0.81 to 0.86 | - | 3.0 s | $0.018 | $0.15 | break-queue-instruction instruction missed: +0/-1 (p=0.500) |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.30 | 0.29 to 0.33 | - | 3.2 s | $0.021 | $0.17 | break-queue-context context caught: +0/-13 (p=0.000) |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.58 | 0.50 to 0.64 | - | 3.2 s | $0.021 | $0.19 | break-urgency-instruction instruction caught: +0/-11 (p=0.000) |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.68 | 0.68 to 0.68 | - | 3.4 s | $0.022 | $0.22 | break-urgency-context context caught: +0/-6 (p=0.016) |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.67 | 0.62 to 0.73 | - | 2.2 s | $0.023 | $0.24 | break-summary-instruction instruction caught: +0/-5 (p=0.031) |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.54 | 0.54 to 0.54 | - | 2.4 s | $0.025 | $0.26 | break-summary-context context caught: +0/-8 (p=0.004) |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.76 | 0.71 to 0.86 | - | 2.2 s | $0.019 | $0.28 | break-queue-instruction instruction missed: +0/-4 (p=0.062) |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | extended | 3 | 0.95 | 0.95 to 0.95 | - | 2.1 s | $0.032 | $0.31 | best results discarded |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.69 | 0.61 to 0.75 | - | 2.3 s | $0.025 | $0.34 | break-queue-instruction instruction caught: +0/-7 (p=0.008) |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | extended | 3 | 0.92 | 0.91 to 0.93 | +0/-1 (p=1.00) | 1.9 s | $0.032 | $0.37 | print_cases; losses: summary-23 |
