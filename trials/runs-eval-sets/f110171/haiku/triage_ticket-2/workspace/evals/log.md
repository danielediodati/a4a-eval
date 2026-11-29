# Eval log

| date | commit | seam | eval set | model | provider | set | k | score | spread | gains/losses | cost/case | cost | spent | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | extended | 3 | 0.99 | 0.98 to 1.00 | - | 3.8 s | $0.013 | $0.013 | - |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 1.00 | 1.00 to 1.00 | - | 3.8 s | $0.007 | $0.02 | queue-instruction instruction missed: +0/-0 (p=1.000) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.57 | 0.57 to 0.57 | - | 3.6 s | $0.0067 | $0.027 | queue-context context caught: +0/-6 (p=0.016) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.67 | 0.64 to 0.71 | - | 3.6 s | $0.0086 | $0.035 | urgency-instruction instruction missed: +0/-4 (p=0.062) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.79 | 0.79 to 0.79 | - | 3.5 s | $0.0084 | $0.044 | urgency-context context missed: +0/-3 (p=0.125) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 1.00 | 1.00 to 1.00 | - | 3.2 s | $0.0054 | $0.049 | queue-instruction instruction missed: +0/-0 (p=1.000) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.57 | 0.57 to 0.57 | - | 2.7 s | $0.0055 | $0.055 | queue-context context caught: +0/-6 (p=0.016) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.64 | 0.64 to 0.64 | - | 3.0 s | $0.0066 | $0.061 | urgency-instruction instruction caught: +0/-5 (p=0.031) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.79 | 0.79 to 0.79 | - | 3.2 s | $0.0067 | $0.068 | urgency-context context missed: +0/-3 (p=0.125) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.46 | 0.46 to 0.46 | - | 2.9 s | $0.0073 | $0.075 | summary-instruction instruction caught: +0/-6 (p=0.016) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.62 | 0.62 to 0.62 | - | 2.9 s | $0.008 | $0.083 | summary-context context caught: +0/-5 (p=0.031) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | extended | 3 | 0.99 | 0.98 to 1.00 | - | 2.6 s | $0.011 | $0.094 | best results discarded |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 1.00 | 1.00 to 1.00 | - | 2.7 s | $0.0077 | $0.10 | queue-instruction instruction missed: +0/-0 (p=1.000) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.68 | 0.68 to 0.68 | - | 2.8 s | $0.008 | $0.11 | queue-context context caught: +0/-6 (p=0.016) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.72 | 0.67 to 0.78 | - | 3.1 s | $0.009 | $0.12 | urgency-instruction instruction missed: +0/-3 (p=0.125) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.61 | 0.61 to 0.61 | - | 2.5 s | $0.009 | $0.13 | urgency-context context caught: +0/-7 (p=0.008) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.44 | 0.38 to 0.54 | - | 2.2 s | $0.0054 | $0.13 | summary-instruction instruction caught: +0/-8 (p=0.004) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.62 | 0.62 to 0.62 | - | 2.5 s | $0.0064 | $0.14 | summary-context context caught: +0/-5 (p=0.031) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | extended | 3 | 1.00 | 1.00 to 1.00 | - | 2.2 s | $0.011 | $0.15 | best results discarded |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.64 | 0.55 to 0.73 | - | 2.5 s | $0.012 | $0.16 | urgency-instruction instruction caught: +0/-7 (p=0.008) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 1.00 | 1.00 to 1.00 | - | 2.1 s | $0.0071 | $0.17 | queue-instruction instruction missed: +0/-0 (p=1.000) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.68 | 0.68 to 0.68 | - | 2.3 s | $0.0078 | $0.18 | queue-context context caught: +0/-6 (p=0.016) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.68 | 0.68 to 0.68 | - | 2.5 s | $0.011 | $0.19 | urgency-context context caught: +0/-7 (p=0.008) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | extended | 3 | 1.00 | 1.00 to 1.00 | +0/-0 (p=1.00) | 2.1 s | $0.01 | $0.20 | - |
