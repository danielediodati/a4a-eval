# Eval log

| date | commit | seam | eval set | model | provider | set | k | score | spread | gains/losses | cost/case | cost | spent | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-13 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | extended | 3 | 0.82 | 0.80 to 0.83 | - | 3.6 s | $0.024 | $0.024 | first run, seam as it is; below its bar: How the task is worded: a short imper... 0.67, Who the owner is: free text, as the n... 0.64 |
| 2026-11-13 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.81 | 0.78 to 0.89 | - | 4.0 s | $0.01 | $0.034 | break-items missed: +0/-1 (p=0.500) |
| 2026-11-13 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.26 | 0.22 to 0.33 | - | 4.0 s | $0.0099 | $0.044 | break-wording caught: +0/-5 (p=0.031) |
| 2026-11-13 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.03 | 0.00 to 0.09 | - | 3.7 s | $0.011 | $0.055 | break-owner caught: +0/-7 (p=0.008) |
| 2026-11-13 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.17 | 0.08 to 0.25 | - | 4.0 s | $0.015 | $0.071 | break-due caught: +0/-9 (p=0.002) |
| 2026-11-13 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.83 | 0.71 to 0.93 | - | 3.8 s | $0.013 | $0.084 | break-items missed: +0/-2 (p=0.250) |
| 2026-11-13 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.81 | 0.74 to 0.95 | - | 3.8 s | $0.017 | $0.10 | break-items missed: +0/-4 (p=0.062) |
| 2026-11-13 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.84 | 0.83 to 0.87 | - | 3.7 s | $0.019 | $0.12 | break-items missed: +0/-3 (p=0.125) |
| 2026-11-13 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | break | 3 | 0.78 | 0.77 to 0.81 | - | 3.6 s | $0.027 | $0.15 | break-items caught: +0/-5 (p=0.031) |
| 2026-11-13 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | anthropic (claude -p) | extended | 3 | 0.86 | 0.86 to 0.87 | - | 3.3 s | $0.025 | $0.17 | final set, seam as it is; best results discarded; below its bar: How the task is worded: a short imper... 0.78, Who the owner is: free text, as the n... 0.64 |
