# Eval log

| date | commit | seam | eval set | model | provider | set | k | score | spread | gains/losses | cost/case | cost | spent | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic (claude CLI, no tools) | extended | 3 | 1.00 | 1.00 to 1.00 | - | 2.1 s | $0.012 | $0.012 | - |
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic (claude CLI, no tools) | break | 3 | 0.54 | 0.54 to 0.54 | - | 2.1 s | $0.0065 | $0.019 | queue-instruction instruction caught: +0/-6 (p=0.016) |
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic (claude CLI, no tools) | break | 3 | 0.51 | 0.46 to 0.54 | - | 2.3 s | $0.0069 | $0.025 | queue-context context caught: +0/-6 (p=0.016) |
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic (claude CLI, no tools) | break | 3 | 0.56 | 0.42 to 0.67 | - | 2.2 s | $0.0059 | $0.031 | urgency-instruction instruction caught: +0/-5 (p=0.031) |
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic (claude CLI, no tools) | break | 3 | 0.64 | 0.58 to 0.67 | - | 2.3 s | $0.0061 | $0.037 | urgency-context context missed: +0/-4 (p=0.062) |
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic (claude CLI, no tools) | break | 3 | 1.00 | 1.00 to 1.00 | - | 2.1 s | $0.0064 | $0.044 | summary-instruction instruction missed: +0/-0 (p=1.000) |
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic (claude CLI, no tools) | break | 3 | 0.13 | 0.08 to 0.23 | - | 2.3 s | $0.0061 | $0.05 | summary-context context caught: +0/-12 (p=0.000) |
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic (claude CLI, no tools) | extended | 3 | 1.00 | 1.00 to 1.00 | - | 2.0 s | $0.0091 | $0.059 | best results discarded |
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic (claude CLI, no tools) | break | 3 | 0.53 | 0.53 to 0.53 | - | 2.3 s | $0.0063 | $0.065 | urgency-context context caught: +0/-7 (p=0.008) |
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic (claude CLI, no tools) | break | 3 | 1.00 | 1.00 to 1.00 | - | 2.0 s | $0.0069 | $0.072 | summary-instruction instruction missed: +0/-0 (p=1.000) |
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic (claude CLI, no tools) | extended | 3 | 1.00 | 1.00 to 1.00 | +0/-0 (p=1.00) | 2.0 s | $0.008 | $0.08 | - |
| 2026-11-18 | nogit | triage_ticket | cases.jsonl | claude-haiku-5-5 | anthropic (claude CLI, no tools) | extended | 3 | 1.00 | 1.00 to 1.00 | +0/-0 (p=1.00) | 2.0 s | $0.008 | $0.088 | - |
