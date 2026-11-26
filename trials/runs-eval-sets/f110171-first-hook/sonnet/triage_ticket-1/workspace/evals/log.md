# Eval log

| date | commit | seam | eval set | model | provider | set | k | score | spread | gains/losses | cost/case | cost | spent | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-26 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 1.00 | 1.00 to 1.00 | - | 2.2 s | $0.02 | $0.02 | - |
| 2026-11-26 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.18 | 0.15 to 0.23 | - | 2.4 s | $0.016 | $0.036 | queue-instruction instruction caught: +0/-11 (p=0.000) |
| 2026-11-26 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.08 | 0.08 to 0.08 | - | 2.8 s | $0.016 | $0.052 | queue-context context caught: +0/-12 (p=0.000) |
| 2026-11-26 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.47 | 0.42 to 0.50 | - | 3.0 s | $0.014 | $0.066 | urgency-instruction instruction caught: +0/-7 (p=0.008) |
| 2026-11-26 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.33 | 0.25 to 0.42 | - | 3.4 s | $0.015 | $0.081 | urgency-context context caught: +0/-8 (p=0.004) |
| 2026-11-26 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.45 | 0.45 to 0.45 | - | 2.5 s | $0.012 | $0.094 | summary-instruction instruction caught: +0/-6 (p=0.016) |
| 2026-11-26 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.18 | 0.18 to 0.18 | - | 3.4 s | $0.014 | $0.11 | summary-context context caught: +0/-9 (p=0.002) |
| 2026-11-26 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 1.00 | 1.00 to 1.00 | - | 2.4 s | $0.02 | $0.13 | best results discarded |
| 2026-11-26 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.45 | 0.45 to 0.45 | - | 2.1 s | $0.012 | $0.14 | summary-instruction instruction caught: +0/-6 (p=0.016) |
| 2026-11-26 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.18 | 0.18 to 0.18 | - | 2.5 s | $0.014 | $0.15 | summary-context context caught: +0/-9 (p=0.002) |
| 2026-11-26 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 1.00 | 1.00 to 1.00 | +0/-0 (p=1.00) | 2.2 s | $0.02 | $0.17 | print cases |
