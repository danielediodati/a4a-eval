# Eval log

| date | commit | seam | eval set | model | provider | set | k | score | spread | gains/losses | cost/case | cost | spent | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-18 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.88 | 0.86 to 0.89 | - | 3.0 s | $0.022 | $0.022 | below its bar: Who the owner is: free text, as the n... 0.70 |
| 2026-11-18 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.96 | 0.88 to 1.00 | - | 3.2 s | $0.0085 | $0.03 | break-a-instr instruction missed: +0/-0 (p=1.000) |
| 2026-11-18 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.38 | 0.38 to 0.38 | - | 3.4 s | $0.011 | $0.041 | break-b-instr instruction caught: +0/-5 (p=0.031) |
| 2026-11-18 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.57 | 0.50 to 0.70 | - | 2.8 s | $0.01 | $0.052 | break-c-instr instruction missed: +0/-2 (p=0.250) |
| 2026-11-18 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.30 | 0.30 to 0.30 | - | 2.4 s | $0.0091 | $0.061 | break-c-ctx context missed: +1/-4 (p=0.188) |
| 2026-11-18 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.20 | 0.20 to 0.20 | - | 2.2 s | $0.0069 | $0.068 | break-d-instr instruction caught: +0/-7 (p=0.008) |
| 2026-11-18 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.17 | 0.10 to 0.20 | - | 4.0 s | $0.013 | $0.08 | break-d-ctx context caught: +0/-7 (p=0.008) |
| 2026-11-18 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.89 | 0.87 to 0.91 | - | 2.9 s | $0.021 | $0.10 | best results discarded |
| 2026-11-18 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.97 | 0.91 to 1.00 | - | 2.6 s | $0.0078 | $0.11 | break-a-instr instruction missed: +0/-0 (p=1.000) |
| 2026-11-18 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.29 | 0.25 to 0.38 | - | 3.3 s | $0.0093 | $0.12 | break-b-instr instruction caught: +0/-5 (p=0.031) |
| 2026-11-18 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.80 | 0.78 to 0.83 | - | 2.7 s | $0.015 | $0.13 | break-c-instr instruction missed: +0/-0 (p=1.000) |
| 2026-11-18 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.11 | 0.11 to 0.11 | - | 2.5 s | $0.014 | $0.15 | break-c-ctx context caught: +0/-13 (p=0.000) |
| 2026-11-18 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.20 | 0.20 to 0.20 | - | 2.2 s | $0.0055 | $0.15 | break-d-instr instruction caught: +0/-7 (p=0.008) |
| 2026-11-18 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.20 | 0.20 to 0.20 | - | 3.9 s | $0.011 | $0.17 | break-d-ctx context caught: +0/-8 (p=0.004) |
