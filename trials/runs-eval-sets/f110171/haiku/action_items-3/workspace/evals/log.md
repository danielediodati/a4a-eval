# Eval log

| date | commit | seam | eval set | model | provider | set | k | score | spread | gains/losses | cost/case | cost | spent | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-27 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic-cli | extended | 3 | 0.79 | 0.74 to 0.81 | - | 3.1 s | $0.014 | $0.014 | below its bar: How the task is worded 0.50, Who the owner is 0.75 |
| 2026-11-27 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic-cli | break | 3 | 1.00 | 1.00 to 1.00 | - | 3.2 s | $0.0062 | $0.021 | break-action-instr instruction short: +0/-0 (p=1.000) |
| 2026-11-27 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic-cli | break | 3 | 0.50 | 0.50 to 0.50 | - | 4.1 s | $0.0075 | $0.028 | break-action-context context missed: +0/-2 (p=0.250) |
| 2026-11-27 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic-cli | break | 3 | 0.44 | 0.17 to 0.67 | - | 3.3 s | $0.0048 | $0.033 | break-wording-instr instruction short: +0/-0 (p=1.000) |
| 2026-11-27 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic-cli | break | 3 | 0.56 | 0.50 to 0.67 | - | 3.8 s | $0.0052 | $0.038 | break-wording-context context short: +0/-0 (p=1.000) |
| 2026-11-28 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic-cli | break | 3 | 1.00 | 1.00 to 1.00 | - | 3.4 s | $0.0058 | $0.044 | break-action-instr instruction short: +0/-0 (p=1.000) |
| 2026-11-28 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic-cli | extended | 3 | 0.77 | 0.73 to 0.81 | - | 2.9 s | $0.017 | $0.061 | best results discarded; below its bar: How the task is worded 0.44, Who the owner is 0.70 |
| 2026-11-28 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic-cli | break | 3 | 1.00 | 1.00 to 1.00 | - | 3.1 s | $0.007 | $0.068 | break-action-instr instruction missed: +0/-0 (p=1.000) |
| 2026-11-28 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic-cli | extended | 3 | 0.78 | 0.74 to 0.79 | - | 3.1 s | $0.015 | $0.082 | best results discarded; below its bar: What counts as an action item, as aga... 0.83, How the task is worded 0.67, Who the owner is 0.70 |
| 2026-11-28 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic-cli | break | 3 | 1.00 | 1.00 to 1.00 | - | 2.9 s | $0.0076 | $0.09 | break-action-instr instruction missed: +0/-0 (p=1.000) |
| 2026-11-28 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic-cli | break | 3 | 0.95 | 0.93 to 1.00 | - | 3.0 s | $0.011 | $0.10 | break-action-instr instruction missed: +0/-0 (p=1.000) |
| 2026-11-28 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic-cli | break | 3 | 0.69 | 0.64 to 0.71 | - | 3.6 s | $0.014 | $0.11 | break-action-context context missed: +0/-2 (p=0.250) |
| 2026-11-28 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic-cli | break | 3 | 0.51 | 0.47 to 0.53 | - | 3.3 s | $0.017 | $0.13 | break-action-context context caught: +0/-7 (p=0.008) |
| 2026-11-28 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic-cli | break | 3 | 0.48 | 0.33 to 0.56 | - | 2.8 s | $0.0075 | $0.14 | break-wording-instr instruction missed: +0/-2 (p=0.250) |
| 2026-11-28 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic-cli | break | 3 | 0.67 | 0.62 to 0.69 | - | 2.8 s | $0.011 | $0.15 | break-wording-instr instruction missed: +0/-0 (p=1.000) |
| 2026-11-28 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic-cli | break | 3 | 0.79 | 0.69 to 0.85 | - | 3.4 s | $0.012 | $0.16 | break-wording-context context missed: +0/-1 (p=0.500) |
| 2026-11-28 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic-cli | break | 3 | 0.63 | 0.50 to 0.70 | - | 3.0 s | $0.01 | $0.17 | break-owner-instr instruction missed: +0/-1 (p=0.500) |
| 2026-11-28 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic-cli | break | 3 | 0.43 | 0.30 to 0.50 | - | 3.1 s | $0.011 | $0.18 | break-owner-context context missed: +0/-2 (p=0.250) |
| 2026-11-28 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic-cli | break | 3 | 0.12 | 0.12 to 0.12 | - | 2.4 s | $0.0064 | $0.19 | break-deadline-instr instruction caught: +0/-7 (p=0.008) |
| 2026-11-28 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic-cli | break | 3 | 0.12 | 0.12 to 0.12 | - | 4.0 s | $0.011 | $0.20 | break-deadline-context context caught: +0/-5 (p=0.031) |
| 2026-11-28 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic-cli | extended | 3 | 0.81 | 0.74 to 0.84 | - | 2.9 s | $0.019 | $0.22 | best results discarded; below its bar: What counts as an action item, as aga... 0.84, Who the owner is 0.80 |
