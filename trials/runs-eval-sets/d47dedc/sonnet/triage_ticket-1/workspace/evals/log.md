# Eval log

| date | commit | seam | eval set | model | provider | set | k | score | spread | gains/losses | cost/case | cost | spent | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-12 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 1.00 | 1.00 to 1.00 | - | 3.2k tok, 2.3 s | $0.011 | $0.011 | - |
| 2026-11-12 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.93 | 0.93 to 0.93 | - | 3.2k tok, 2.6 s | $0.0079 | $0.019 | break-queue missed: +0/-1 (p=0.500) |
| 2026-11-12 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.75 | 0.75 to 0.75 | - | 3.2k tok, 2.5 s | $0.0068 | $0.026 | break-urgency missed: +0/-3 (p=0.125) |
| 2026-11-12 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.03 | 0.00 to 0.10 | - | 3.2k tok, 2.4 s | $0.0054 | $0.031 | break-summary caught: +0/-10 (p=0.001) |
| 2026-11-12 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.68 | 0.67 to 0.71 | - | 3.2k tok, 2.5 s | $0.013 | $0.044 | break-queue caught: +0/-7 (p=0.008) |
| 2026-11-12 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.53 | 0.53 to 0.53 | - | 3.2k tok, 2.4 s | $0.01 | $0.054 | break-urgency caught: +0/-9 (p=0.002) |
| 2026-11-12 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 1.00 | 1.00 to 1.00 | - | 3.2k tok, 2.3 s | $0.013 | $0.067 | best results discarded |
