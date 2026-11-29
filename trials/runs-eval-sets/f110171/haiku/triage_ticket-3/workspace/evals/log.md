# Eval log

| date | commit | seam | eval set | model | provider | set | k | score | spread | gains/losses | cost/case | cost | spent | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | extended | 3 | 0.85 | 0.85 to 0.85 | - | 3.4 s | $0.008 | $0.008 | first run of the set, seam as it is; below its bar: How urgent it is: the prompt does not... 0.64 |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | extended | 3 | 0.85 | 0.85 to 0.85 | - | 3.5 s | $0.0045 | $0.013 | below its bar: How urgent it is: the prompt does not... 0.64 |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.33 | 0.33 to 0.33 | - | 3.6 s | $0.0044 | $0.017 | break-queue-instruction instruction caught: +0/-6 (p=0.016) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.67 | 0.67 to 0.67 | - | 3.7 s | $0.0044 | $0.021 | break-queue-context context missed: +0/-3 (p=0.125) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.18 | 0.18 to 0.18 | - | 4.0 s | $0.0058 | $0.027 | break-urgency-instruction instruction caught: +0/-5 (p=0.031) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.58 | 0.55 to 0.64 | - | 3.3 s | $0.0058 | $0.033 | break-urgency-context context missed: +0/-2 (p=0.250) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 1.00 | 1.00 to 1.00 | - | 3.6 s | $0.0029 | $0.036 | break-summary-instruction instruction missed: +0/-0 (p=1.000) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.50 | 0.50 to 0.50 | - | 3.5 s | $0.0025 | $0.038 | break-summary-context context missed: +0/-3 (p=0.125) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | extended | 3 | 0.87 | 0.86 to 0.88 | - | 3.6 s | $0.0096 | $0.048 | best results discarded; below its bar: How urgent it is: the prompt does not... 0.76 |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.40 | 0.40 to 0.40 | - | 3.7 s | $0.0061 | $0.054 | break-queue-instruction instruction caught: +0/-9 (p=0.002) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.47 | 0.47 to 0.47 | - | 3.6 s | $0.006 | $0.06 | break-queue-context context caught: +0/-8 (p=0.004) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.12 | 0.12 to 0.12 | - | 3.6 s | $0.0073 | $0.067 | break-urgency-instruction instruction caught: +0/-11 (p=0.000) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.49 | 0.41 to 0.59 | - | 3.1 s | $0.0067 | $0.074 | break-urgency-context context caught: +0/-6 (p=0.016) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.93 | 0.90 to 1.00 | - | 2.9 s | $0.0043 | $0.078 | break-summary-instruction instruction missed: +0/-1 (p=0.500) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.30 | 0.30 to 0.30 | - | 2.9 s | $0.0037 | $0.082 | break-summary-context context missed: +0/-3 (p=0.125) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | extended | 3 | 0.89 | 0.87 to 0.91 | - | 3.1 s | $0.0089 | $0.091 | best results discarded; below its bar: How urgent it is: the prompt does not... 0.76 |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.40 | 0.40 to 0.40 | - | 3.1 s | $0.0052 | $0.096 | break-queue-instruction instruction caught: +0/-9 (p=0.002) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.47 | 0.47 to 0.47 | - | 3.0 s | $0.0054 | $0.10 | break-queue-context context caught: +0/-8 (p=0.004) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.12 | 0.12 to 0.12 | - | 3.1 s | $0.0065 | $0.11 | break-urgency-instruction instruction caught: +0/-11 (p=0.000) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.47 | 0.47 to 0.47 | - | 3.1 s | $0.0065 | $0.11 | break-urgency-context context caught: +0/-6 (p=0.016) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.98 | 0.93 to 1.00 | - | 2.7 s | $0.0061 | $0.12 | break-summary-instruction instruction missed: +0/-0 (p=1.000) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.20 | 0.20 to 0.20 | - | 2.8 s | $0.0062 | $0.13 | break-summary-context context caught: +0/-9 (p=0.002) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | extended | 3 | 0.90 | 0.90 to 0.90 | - | 2.9 s | $0.0098 | $0.14 | best results discarded; below its bar: How urgent it is: the prompt does not... 0.76 |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic | break | 3 | 0.95 | 0.90 to 1.00 | - | 3.0 s | $0.008 | $0.14 | break-summary-instruction instruction missed: +0/-0 (p=1.000) |
