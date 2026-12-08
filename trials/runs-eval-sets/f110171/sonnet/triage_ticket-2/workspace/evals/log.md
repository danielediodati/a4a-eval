# Eval log

| date | commit | seam | eval set | model | provider | set | k | score | spread | gains/losses | cost/case | cost | spent | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 1.00 | 1.00 to 1.00 | - | 0.8k tok, 2.9 s | $0.019 | $0.019 | - |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.88 | 0.73 to 1.00 | - | 0.9k tok, 2.9 s | $0.013 | $0.031 | queue-instruction instruction missed: +0/-1 (p=0.500) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.18 | 0.18 to 0.18 | - | 0.8k tok, 3.0 s | $0.013 | $0.044 | queue-context context caught: +0/-9 (p=0.002) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.97 | 0.91 to 1.00 | - | 0.8k tok, 2.7 s | $0.012 | $0.056 | urgency-instruction instruction missed: +0/-0 (p=1.000) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.21 | 0.18 to 0.27 | - | 0.9k tok, 3.3 s | $0.013 | $0.07 | urgency-context context caught: +0/-9 (p=0.002) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.61 | 0.55 to 0.64 | - | 0.8k tok, 2.6 s | $0.012 | $0.082 | summary-instruction instruction missed: +0/-4 (p=0.062) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.09 | 0.09 to 0.09 | - | 0.8k tok, 3.1 s | $0.013 | $0.094 | summary-context context caught: +0/-10 (p=0.001) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 1.00 | 1.00 to 1.00 | - | 0.8k tok, 2.9 s | $0.028 | $0.12 | best results discarded |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.89 | 0.83 to 0.94 | - | 0.9k tok, 3.1 s | $0.021 | $0.14 | queue-instruction instruction missed: +0/-1 (p=0.500) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.11 | 0.11 to 0.11 | - | 0.9k tok, 3.3 s | $0.021 | $0.16 | queue-context context caught: +0/-16 (p=0.000) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.98 | 0.94 to 1.00 | - | 0.8k tok, 2.6 s | $0.02 | $0.18 | urgency-instruction instruction missed: +0/-0 (p=1.000) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.28 | 0.28 to 0.28 | - | 0.9k tok, 3.4 s | $0.021 | $0.21 | urgency-context context caught: +0/-13 (p=0.000) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.47 | 0.40 to 0.53 | - | 0.8k tok, 2.6 s | $0.016 | $0.22 | summary-instruction instruction caught: +0/-7 (p=0.008) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.07 | 0.07 to 0.07 | - | 0.9k tok, 3.3 s | $0.018 | $0.24 | summary-context context caught: +0/-14 (p=0.000) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 1.00 | 1.00 to 1.00 | - | 0.8k tok, 2.8 s | $0.035 | $0.27 | best results discarded |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.86 | 0.75 to 0.92 | - | 0.9k tok, 3.0 s | $0.028 | $0.30 | queue-instruction instruction missed: +0/-3 (p=0.125) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.08 | 0.08 to 0.08 | - | 0.9k tok, 3.4 s | $0.029 | $0.33 | queue-context context caught: +0/-22 (p=0.000) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.94 | 0.92 to 1.00 | - | 0.8k tok, 2.8 s | $0.026 | $0.36 | urgency-instruction instruction missed: +0/-0 (p=1.000) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.47 | 0.46 to 0.50 | - | 0.9k tok, 3.5 s | $0.028 | $0.39 | urgency-context context caught: +0/-13 (p=0.000) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.49 | 0.47 to 0.53 | - | 0.8k tok, 2.7 s | $0.016 | $0.40 | summary-instruction instruction caught: +0/-8 (p=0.004) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.07 | 0.07 to 0.07 | - | 0.9k tok, 4.3 s | $0.018 | $0.42 | summary-context context caught: +0/-14 (p=0.000) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 1.00 | 1.00 to 1.00 | - | 0.8k tok, 2.9 s | $0.043 | $0.46 | best results discarded |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.90 | 0.88 to 0.91 | - | 0.9k tok, 3.1 s | $0.038 | $0.50 | queue-instruction instruction missed: +0/-1 (p=0.500) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.08 | 0.06 to 0.09 | - | 0.9k tok, 3.5 s | $0.039 | $0.54 | queue-context context caught: +0/-29 (p=0.000) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.99 | 0.97 to 1.00 | - | 0.8k tok, 2.8 s | $0.033 | $0.57 | urgency-instruction instruction missed: +0/-0 (p=1.000) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.39 | 0.37 to 0.40 | - | 0.9k tok, 3.6 s | $0.036 | $0.61 | urgency-context context caught: +0/-18 (p=0.000) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.53 | 0.53 to 0.53 | - | 0.8k tok, 2.7 s | $0.016 | $0.62 | summary-instruction instruction caught: +0/-7 (p=0.008) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.07 | 0.07 to 0.07 | - | 0.9k tok, 3.4 s | $0.018 | $0.64 | summary-context context caught: +0/-14 (p=0.000) |
| 2026-11-27 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 1.00 | 1.00 to 1.00 | +0/-0 (p=1.00) | 0.8k tok, 3.0 s | $0.043 | $0.68 | print_cases |
