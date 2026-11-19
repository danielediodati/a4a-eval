# Eval log

| date | commit | seam | eval set | model | provider | set | k | score | spread | gains/losses | cost/case | cost | spent | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 1.00 | 1.00 to 1.00 | - | 0.1k tok, 2.2 s | $0.0081 | $0.0081 | - |
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.47 | 0.40 to 0.50 | - | 0.1k tok, 2.3 s | $0.005 | $0.013 | break-queue-instr instruction caught: +0/-5 (p=0.031) |
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.57 | 0.50 to 0.60 | - | 0.1k tok, 5.2 s | $0.0048 | $0.018 | break-queue-ctx context missed: +0/-4 (p=0.062) |
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.30 | 0.22 to 0.33 | - | 0.1k tok, 5.0 s | $0.0047 | $0.023 | break-urgency-instr instruction caught: +0/-6 (p=0.016) |
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.56 | 0.56 to 0.56 | - | 0.1k tok, 2.5 s | $0.0051 | $0.028 | break-urgency-ctx context missed: +0/-4 (p=0.062) |
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 0.0k tok, 3.7 s | $0.0038 | $0.032 | break-summary-instr instruction caught: +0/-8 (p=0.004) |
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.12 | 0.12 to 0.12 | - | 0.1k tok, 6.1 s | $0.003 | $0.035 | break-summary-ctx context caught: +0/-7 (p=0.008) |
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 1.00 | 1.00 to 1.00 | - | 0.1k tok, 4.2 s | $0.0087 | $0.043 | best results discarded |
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.48 | 0.44 to 0.50 | - | 0.1k tok, 4.8 s | $0.0067 | $0.05 | break-queue-instr instruction caught: +0/-8 (p=0.004) |
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.31 | 0.31 to 0.31 | - | 0.1k tok, 4.6 s | $0.0067 | $0.057 | break-queue-ctx context caught: +0/-11 (p=0.000) |
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.19 | 0.14 to 0.21 | - | 0.1k tok, 3.2 s | $0.006 | $0.063 | break-urgency-instr instruction caught: +0/-11 (p=0.000) |
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.43 | 0.43 to 0.43 | - | 0.1k tok, 5.2 s | $0.0062 | $0.069 | break-urgency-ctx context caught: +0/-8 (p=0.004) |
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.04 | 0.00 to 0.12 | - | 0.0k tok, 3.0 s | $0.0026 | $0.071 | break-summary-instr instruction caught: +0/-8 (p=0.004) |
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.08 | 0.00 to 0.12 | - | 0.1k tok, 4.7 s | $0.0029 | $0.074 | break-summary-ctx context caught: +0/-7 (p=0.008) |
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 1.00 | 1.00 to 1.00 | +0/-0 (p=1.00) | 0.1k tok, 4.6 s | $0.007 | $0.081 | - |
