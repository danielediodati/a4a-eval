# Eval log

| date | commit | seam | eval set | model | provider | set | k | score | spread | gains/losses | cost/case | cost | spent | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic-claude-cli | extended | 3 | 0.97 | 0.97 to 0.97 | - | 2.8 s | $0.0098 | $0.0098 | - |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic-claude-cli | break | 3 | 0.45 | 0.45 to 0.45 | - | 2.4 s | $0.0055 | $0.015 | queue-instruction instruction caught: +0/-6 (p=0.016) |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic-claude-cli | break | 3 | 0.45 | 0.45 to 0.45 | - | 2.2 s | $0.0057 | $0.021 | queue-context context caught: +0/-6 (p=0.016) |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic-claude-cli | break | 3 | 1.00 | 1.00 to 1.00 | - | 2.1 s | $0.0055 | $0.026 | urgency-instruction instruction missed: +0/-0 (p=1.000) |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic-claude-cli | break | 3 | 0.45 | 0.45 to 0.45 | - | 2.2 s | $0.005 | $0.031 | urgency-context context caught: +0/-6 (p=0.016) |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic-claude-cli | break | 3 | 0.85 | 0.82 to 0.91 | - | 1.8 s | $0.005 | $0.036 | summary-instruction instruction missed: +0/-2 (p=0.250) |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic-claude-cli | break | 3 | 0.36 | 0.36 to 0.36 | - | 1.9 s | $0.0041 | $0.041 | summary-context context caught: +0/-7 (p=0.008) |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic-claude-cli | extended | 3 | 0.88 | 0.87 to 0.90 | - | 1.9 s | $0.0078 | $0.048 | cases urgency-12 to urgency-17 added: the urgency instruction break was missed; best results discarded; below its bar: How urgent it is 0.71 |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic-claude-cli | extended | 3 | 0.89 | 0.87 to 0.90 | - | 1.9 s | $0.0069 | $0.055 | below its bar: How urgent it is 0.76 |
| 2026-11-21 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic-claude-cli | extended | 3 | 0.98 | 0.97 to 1.00 | - | 1.9 s | $0.0058 | $0.061 | best results discarded |
