# Eval log

| date | commit | seam | eval set | model | provider | set | k | score | spread | gains/losses | cost/case | cost | spent | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-23 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | extended | 3 | 0.86 | 0.82 to 0.91 | - | 3.3 s | $0.032 | $0.032 | - |
| 2026-11-23 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | extended | 3 | 0.86 | 0.80 to 0.91 | - | 4.9 s | $0.028 | $0.06 | best results discarded; below its bar: What counts as an action item 0.80 |
| 2026-11-23 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.80 | 0.70 to 0.90 | - | 4.5 s | $0.015 | $0.075 | break-a-instr instruction missed: +0/-0 (p=1.000) |
| 2026-11-23 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.30 | 0.30 to 0.30 | - | 4.6 s | $0.015 | $0.089 | break-a-ctx context missed: +0/-4 (p=0.062) |
| 2026-11-23 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.60 | 0.50 to 0.70 | - | 4.4 s | $0.014 | $0.10 | break-b-instr instruction missed: +0/-3 (p=0.125) |
| 2026-11-23 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.81 | 0.75 to 0.83 | - | 4.2 s | $0.016 | $0.12 | break-c-instr instruction missed: +0/-0 (p=1.000) |
| 2026-11-23 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.17 | 0.17 to 0.17 | - | 4.2 s | $0.015 | $0.13 | break-c-ctx context caught: +0/-8 (p=0.004) |
| 2026-11-23 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.17 | 0.17 to 0.17 | - | 3.4 s | $0.014 | $0.15 | break-d-instr instruction caught: +0/-7 (p=0.008) |
| 2026-11-23 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.25 | 0.25 to 0.25 | - | 5.1 s | $0.019 | $0.17 | break-d-ctx context caught: +0/-5 (p=0.031) |
| 2026-11-23 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | extended | 3 | 0.85 | 0.83 to 0.87 | - | 4.7 s | $0.039 | $0.21 | best results discarded |
| 2026-11-23 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | extended | 3 | 0.89 | 0.86 to 0.92 | - | 4.5 s | $0.037 | $0.24 | best results discarded |
| 2026-11-23 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.82 | 0.76 to 0.88 | - | 4.6 s | $0.024 | $0.27 | break-a-instr instruction missed: +0/-1 (p=0.500) |
| 2026-11-23 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.18 | 0.18 to 0.18 | - | 4.9 s | $0.022 | $0.29 | break-a-ctx context caught: +0/-12 (p=0.000) |
| 2026-11-23 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.56 | 0.50 to 0.62 | - | 3.6 s | $0.019 | $0.31 | break-b-instr instruction missed: +0/-3 (p=0.125) |
| 2026-11-23 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.67 | 0.61 to 0.72 | - | 4.4 s | $0.024 | $0.33 | break-c-instr instruction missed: +0/-4 (p=0.062) |
| 2026-11-23 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.11 | 0.11 to 0.11 | - | 4.4 s | $0.021 | $0.35 | break-c-ctx context caught: +0/-13 (p=0.000) |
| 2026-11-23 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.22 | 0.17 to 0.33 | - | 3.5 s | $0.013 | $0.36 | break-d-instr instruction caught: +0/-8 (p=0.004) |
| 2026-11-23 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.22 | 0.17 to 0.25 | - | 4.8 s | $0.018 | $0.38 | break-d-ctx context caught: +0/-7 (p=0.008) |
| 2026-11-23 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | extended | 3 | 0.89 | 0.88 to 0.91 | - | 3.9 s | $0.051 | $0.43 | best results discarded |
| 2026-11-23 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.91 | 0.88 to 0.96 | - | 4.2 s | $0.032 | $0.47 | break-a-instr instruction missed: +0/-1 (p=0.500) |
| 2026-11-23 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.12 | 0.12 to 0.12 | - | 4.0 s | $0.032 | $0.50 | break-a-ctx context caught: +0/-20 (p=0.000) |
| 2026-11-23 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.62 | 0.54 to 0.67 | - | 3.7 s | $0.027 | $0.52 | break-b-instr instruction missed: +0/-1 (p=0.500) |
| 2026-11-23 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.64 | 0.62 to 0.67 | - | 4.1 s | $0.032 | $0.56 | break-c-instr instruction caught: +0/-6 (p=0.016) |
| 2026-11-23 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.08 | 0.08 to 0.08 | - | 3.7 s | $0.028 | $0.58 | break-c-ctx context caught: +0/-16 (p=0.000) |
| 2026-11-23 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.19 | 0.17 to 0.25 | - | 3.4 s | $0.013 | $0.60 | break-d-instr instruction caught: +0/-7 (p=0.008) |
| 2026-11-23 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.22 | 0.17 to 0.25 | - | 4.9 s | $0.017 | $0.61 | break-d-ctx context caught: +0/-7 (p=0.008) |
| 2026-11-23 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | extended | 3 | 0.90 | 0.87 to 0.93 | - | 3.0 s | $0.06 | $0.67 | best results discarded |
| 2026-11-23 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.50 | 0.50 to 0.50 | - | 2.8 s | $0.037 | $0.71 | break-b-instr instruction caught: +0/-6 (p=0.016) |
| 2026-11-23 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.90 | 0.87 to 0.94 | - | 2.8 s | $0.039 | $0.75 | break-a-instr instruction missed: +0/-1 (p=0.500) |
| 2026-11-23 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | extended | 3 | 0.90 | 0.88 to 0.93 | +0/-2 (p=1.00) | 2.7 s | $0.058 | $0.81 | cases command; losses: ai-b09, ai-c15; now passing, known failures: ai-d01, ai-a06, ai-b03, ai-c09, ai-a17, ai-b17, ai-b21, ai-b26, ai-b27 |
