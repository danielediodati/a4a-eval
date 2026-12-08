# Eval log

| date | commit | seam | eval set | model | provider | set | k | score | spread | gains/losses | cost/case | cost | spent | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-13 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | extended | 3 | 0.96 | 0.94 to 0.97 | - | 2.1 s | $0.012 | $0.012 | lines.py |
| 2026-11-13 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.42 | 0.42 to 0.42 | - | 2.6 s | $0.0062 | $0.018 | break-queue caught: +0/-7 (p=0.008) |
| 2026-11-13 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.42 | 0.33 to 0.50 | - | 2.8 s | $0.0071 | $0.025 | break-urgency caught: +0/-6 (p=0.016) |
| 2026-11-13 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 1.00 | 1.00 to 1.00 | - | 2.7 s | $0.0048 | $0.03 | break-summary missed: +0/-0 (p=1.000) |
| 2026-11-13 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.89 | 0.89 to 0.89 | - | 2.6 s | $0.0044 | $0.034 | break-summary missed: +0/-1 (p=0.500) |
| 2026-11-13 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.64 | 0.57 to 0.71 | - | 3.5 s | $0.0061 | $0.04 | break-summary missed: +0/-4 (p=0.062) |
| 2026-11-13 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.63 | 0.61 to 0.67 | - | 2.6 s | $0.0071 | $0.047 | break-summary caught: +0/-6 (p=0.016) |
| 2026-11-13 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | extended | 3 | 0.95 | 0.95 to 0.95 | - | 2.9 s | $0.0081 | $0.056 | lines.py; best results discarded |
