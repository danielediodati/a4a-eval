# Eval log

| date | commit | seam | eval set | model | provider | set | k | score | spread | gains/losses | cost/case | cost | spent | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-01 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | extended | 3 | 0.95 | 0.92 to 0.96 | - | 2.1 s | $0.0071 | $0.0071 | - |
| 2026-12-01 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.44 | 0.44 to 0.44 | - | 2.1 s | $0.0045 | $0.012 | queue-instruction instruction caught: +0/-5 (p=0.031) |
| 2026-12-01 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.67 | 0.67 to 0.67 | - | 2.2 s | $0.0046 | $0.016 | queue-context context missed: +0/-3 (p=0.125) |
| 2026-12-01 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.44 | 0.44 to 0.44 | - | 2.3 s | $0.0047 | $0.021 | urgency-instruction instruction caught: +0/-5 (p=0.031) |
| 2026-12-01 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.81 | 0.78 to 0.89 | - | 2.2 s | $0.0045 | $0.025 | urgency-context context missed: +0/-1 (p=0.500) |
| 2026-12-01 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.92 | 0.88 to 1.00 | - | 2.1 s | $0.004 | $0.029 | summary-instruction instruction missed: +0/-0 (p=1.000) |
| 2026-12-01 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.58 | 0.50 to 0.62 | - | 2.1 s | $0.0028 | $0.032 | summary-context context missed: +0/-2 (p=0.250) |
| 2026-12-01 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | extended | 3 | 0.95 | 0.92 to 0.97 | - | 2.1 s | $0.0085 | $0.041 | best results discarded |
| 2026-12-01 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.38 | 0.38 to 0.38 | - | 2.1 s | $0.0053 | $0.046 | queue-instruction instruction caught: +0/-8 (p=0.004) |
| 2026-12-01 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.46 | 0.46 to 0.46 | - | 2.2 s | $0.0051 | $0.051 | queue-context context caught: +0/-7 (p=0.008) |
| 2026-12-01 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.38 | 0.38 to 0.38 | - | 2.3 s | $0.0055 | $0.056 | urgency-instruction instruction caught: +0/-8 (p=0.004) |
| 2026-12-01 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.64 | 0.62 to 0.69 | - | 2.3 s | $0.005 | $0.062 | urgency-context context missed: +0/-4 (p=0.062) |
| 2026-12-01 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.85 | 0.85 to 0.85 | - | 2.1 s | $0.0052 | $0.067 | summary-instruction instruction missed: +0/-1 (p=0.500) |
| 2026-12-01 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.41 | 0.38 to 0.46 | - | 2.2 s | $0.0049 | $0.072 | summary-context context caught: +0/-6 (p=0.016) |
| 2026-12-01 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | extended | 3 | 0.94 | 0.92 to 0.95 | +0/-0 (p=1.00) | 2.2 s | $0.0068 | $0.078 | - |
