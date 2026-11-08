# Eval log

| date | commit | seam | eval set | model | provider | set | k | score | spread | gains/losses | cost/case | cost | spent | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-07 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic | core | 3 | 0.76 | 0.67 to 0.80 | - | 3.0 s | $0.0094 | $0.0094 | extract_invoice initial eval set |
| 2026-11-07 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic | core | 3 | 0.80 | 0.80 to 0.80 | - | 2.7 s | $0.0064 | $0.016 | full set, one run with --target 0, for the whole-set share |
| 2026-11-07 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic | extended | 3 | 0.87 | 0.87 to 0.87 | - | 2.7 s | $0.007 | $0.023 | full set, one run with --target 0, for the whole-set share |
| 2026-11-07 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic | core | 3 | 0.76 | 0.73 to 0.80 | - | 2.8 s | $0.0065 | $0.029 | extract_invoice whole set |
| 2026-11-07 | nogit | extract_invoice | cases.jsonl | claude-haiku-5-5 | anthropic | extended | 3 | 0.84 | 0.83 to 0.87 | +0/-1 (p=1.00) | 2.7 s | $0.0042 | $0.033 | extract_invoice whole set; losses: core-07 |
