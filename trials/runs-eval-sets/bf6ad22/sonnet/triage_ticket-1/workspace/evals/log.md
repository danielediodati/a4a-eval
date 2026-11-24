# Eval log

| date | commit | seam | eval set | model | provider | set | k | score | spread | gains/losses | cost/case | cost | spent | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | extended | 3 | 0.95 | 0.95 to 0.95 | - | 2.1 s | $0.02 | $0.02 | - |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.12 | 0.12 to 0.12 | - | 2.2 s | $0.014 | $0.034 | break-queue-instruction instruction caught: +0/-14 (p=0.000) |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.54 | 0.50 to 0.56 | - | 2.3 s | $0.015 | $0.049 | break-queue-context context caught: +0/-7 (p=0.008) |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.27 | 0.27 to 0.27 | - | 2.2 s | $0.013 | $0.063 | break-urgency-instruction instruction caught: +0/-11 (p=0.000) |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.44 | 0.40 to 0.47 | - | 2.5 s | $0.015 | $0.077 | break-urgency-context context caught: +0/-8 (p=0.004) |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.00 | 0.00 to 0.00 | - | 2.0 s | $0.0083 | $0.086 | break-summary-instruction instruction caught: +0/-9 (p=0.002) |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.00 | 0.00 to 0.00 | - | 2.5 s | $0.01 | $0.096 | break-summary-context context caught: +0/-8 (p=0.004) |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | extended | 3 | 0.93 | 0.93 to 0.95 | +0/-1 (p=1.00) | 2.1 s | $0.017 | $0.11 | print_cases.py; losses: summary-08 |
