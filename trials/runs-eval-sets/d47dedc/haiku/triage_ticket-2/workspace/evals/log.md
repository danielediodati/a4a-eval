# Eval log

| date | commit | seam | eval set | model | provider | set | k | score | spread | gains/losses | cost/case | cost | spent | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-13 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | extended | 3 | 0.89 | 0.88 to 0.92 | - | 2.1 s | $0.0068 | $0.0068 | below its bar: How urgent it is: the prompt does not... 0.71 |
| 2026-11-13 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.33 | 0.33 to 0.33 | - | 2.2 s | $0.005 | $0.012 | break-queue caught: +0/-6 (p=0.016) |
| 2026-11-13 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.76 | 0.71 to 0.86 | - | 2.2 s | $0.0035 | $0.015 | break-urgency missed: +1/-1 (p=0.750) |
| 2026-11-13 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.00 | 0.00 to 0.00 | - | 2.1 s | $0.0036 | $0.019 | break-summary caught: +0/-7 (p=0.008) |
| 2026-11-13 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.56 | 0.50 to 0.58 | - | 2.2 s | $0.0057 | $0.025 | break-urgency missed: +1/-2 (p=0.500) |
| 2026-11-13 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.53 | 0.53 to 0.53 | - | 2.2 s | $0.0074 | $0.032 | break-urgency missed: +3/-4 (p=0.500) |
| 2026-11-13 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | extended | 3 | 0.75 | 0.71 to 0.76 | - | 2.1 s | $0.006 | $0.038 | best results discarded; below its bar: How urgent it is: the prompt does not... 0.47 |
