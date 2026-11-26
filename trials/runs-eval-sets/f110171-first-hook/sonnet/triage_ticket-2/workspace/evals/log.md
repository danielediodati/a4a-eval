# Eval log

| date | commit | seam | eval set | model | provider | set | k | score | spread | gains/losses | cost/case | cost | spent | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-26 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude -p | extended | 3 | 1.00 | 1.00 to 1.00 | - | 2.4 s | $0.02 | $0.02 | - |
| 2026-11-26 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude -p | break | 3 | 0.23 | 0.23 to 0.23 | - | 2.8 s | $0.015 | $0.035 | queue-instruction instruction caught: +0/-10 (p=0.001) |
| 2026-11-26 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude -p | break | 3 | 0.23 | 0.23 to 0.23 | - | 2.8 s | $0.015 | $0.05 | queue-context context caught: +0/-10 (p=0.001) |
| 2026-11-26 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude -p | break | 3 | 0.03 | 0.00 to 0.08 | - | 2.7 s | $0.014 | $0.064 | urgency-instruction instruction caught: +0/-12 (p=0.000) |
| 2026-11-26 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude -p | break | 3 | 0.33 | 0.33 to 0.33 | - | 3.2 s | $0.015 | $0.078 | urgency-context context caught: +0/-8 (p=0.004) |
| 2026-11-26 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude -p | break | 3 | 0.83 | 0.70 to 0.90 | - | 2.0 s | $0.011 | $0.089 | summary-instruction instruction missed: +0/-1 (p=0.500) |
| 2026-11-26 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude -p | break | 3 | 0.00 | 0.00 to 0.00 | - | 2.8 s | $0.011 | $0.10 | summary-context context caught: +0/-10 (p=0.001) |
| 2026-11-26 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude -p | extended | 3 | 0.99 | 0.98 to 1.00 | - | 2.5 s | $0.023 | $0.12 | best results discarded |
| 2026-11-26 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude -p | break | 3 | 0.62 | 0.62 to 0.62 | - | 2.3 s | $0.018 | $0.14 | summary-instruction instruction caught: +0/-6 (p=0.016) |
| 2026-11-26 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude -p | break | 3 | 0.00 | 0.00 to 0.00 | - | 2.7 s | $0.018 | $0.16 | summary-context context caught: +0/-14 (p=0.000) |
| 2026-11-26 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude -p | extended | 3 | 0.98 | 0.98 to 0.98 | +0/-0 (p=1.00) | 2.4 s | $0.023 | $0.18 | case listing |
