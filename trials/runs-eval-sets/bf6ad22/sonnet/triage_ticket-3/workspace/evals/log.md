# Eval log

| date | commit | seam | eval set | model | provider | set | k | score | spread | gains/losses | cost/case | cost | spent | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | extended | 3 | 0.99 | 0.98 to 1.00 | - | 2.5 s | $0.013 | $0.013 | - |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.33 | 0.33 to 0.33 | - | 2.9 s | $0.0089 | $0.022 | break-queue-instruction instruction caught: +0/-10 (p=0.001) |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.53 | 0.53 to 0.53 | - | 2.8 s | $0.01 | $0.032 | break-queue-context context caught: +0/-7 (p=0.008) |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.69 | 0.67 to 0.73 | - | 2.8 s | $0.0091 | $0.042 | break-urgency-instruction-high instruction missed: +0/-4 (p=0.062) |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.69 | 0.67 to 0.73 | - | 3.0 s | $0.0093 | $0.051 | break-urgency-instruction-low instruction caught: +0/-5 (p=0.031) |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.64 | 0.60 to 0.67 | - | 3.3 s | $0.01 | $0.061 | break-urgency-context context caught: +0/-5 (p=0.031) |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.27 | 0.27 to 0.27 | - | 3.3 s | $0.0062 | $0.067 | break-summary-instruction instruction caught: +0/-7 (p=0.008) |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.09 | 0.09 to 0.09 | - | 3.4 s | $0.0081 | $0.075 | break-summary-context context caught: +0/-9 (p=0.002) |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | extended | 3 | 1.00 | 1.00 to 1.00 | - | 2.8 s | $0.013 | $0.088 | best results discarded |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.40 | 0.33 to 0.47 | - | 2.5 s | $0.0081 | $0.096 | break-queue-instruction instruction caught: +0/-9 (p=0.002) |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.53 | 0.53 to 0.53 | - | 2.8 s | $0.0096 | $0.11 | break-queue-context context caught: +0/-7 (p=0.008) |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.57 | 0.55 to 0.60 | - | 2.5 s | $0.011 | $0.12 | break-urgency-instruction-high instruction caught: +0/-8 (p=0.004) |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.75 | 0.70 to 0.80 | - | 2.8 s | $0.012 | $0.13 | break-urgency-instruction-low instruction caught: +0/-6 (p=0.016) |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.48 | 0.45 to 0.50 | - | 2.9 s | $0.014 | $0.14 | break-urgency-context context caught: +0/-10 (p=0.001) |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.27 | 0.27 to 0.27 | - | 2.6 s | $0.0053 | $0.15 | break-summary-instruction instruction caught: +0/-7 (p=0.008) |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.06 | 0.00 to 0.09 | - | 3.0 s | $0.0078 | $0.16 | break-summary-context context caught: +0/-9 (p=0.002) |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | extended | 3 | 0.99 | 0.98 to 1.00 | +0/-0 (p=1.00) | 2.6 s | $0.012 | $0.17 | cases command |
