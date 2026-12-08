# Eval log

| date | commit | seam | eval set | model | provider | set | k | score | spread | gains/losses | cost/case | cost | spent | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-28 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.89 | 0.85 to 0.91 | - | 1.1k tok, 3.5 s | $0.043 | $0.043 | below its bar: Who the owner is 0.73 |
| 2026-11-28 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.88 | 0.87 to 0.89 | - | 1.1k tok, 4.2 s | $0.042 | $0.085 | best results discarded; below its bar: Who the owner is 0.73 |
| 2026-11-28 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.77 | 0.69 to 0.85 | - | 1.1k tok, 3.7 s | $0.019 | $0.10 | counts-instr instruction missed: +0/-2 (p=0.250) |
| 2026-11-28 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.31 | 0.31 to 0.31 | - | 1.0k tok, 3.2 s | $0.017 | $0.12 | counts-context context caught: +0/-7 (p=0.008) |
| 2026-11-28 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.03 | 0.00 to 0.08 | - | 1.1k tok, 3.8 s | $0.02 | $0.14 | word-instr instruction caught: +0/-8 (p=0.004) |
| 2026-11-28 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.22 | 0.17 to 0.25 | - | 1.2k tok, 3.6 s | $0.021 | $0.16 | word-context context caught: +0/-7 (p=0.008) |
| 2026-11-28 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.09 | 0.07 to 0.13 | - | 1.2k tok, 3.7 s | $0.028 | $0.19 | owner-instr instruction caught: +0/-8 (p=0.004) |
| 2026-11-28 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.27 | 0.27 to 0.27 | - | 1.3k tok, 4.2 s | $0.03 | $0.22 | owner-context context caught: +0/-6 (p=0.016) |
| 2026-11-28 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.33 | 0.33 to 0.33 | - | 1.1k tok, 3.4 s | $0.025 | $0.24 | due-instr instruction caught: +0/-10 (p=0.001) |
| 2026-11-28 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.33 | 0.33 to 0.33 | - | 1.2k tok, 3.7 s | $0.028 | $0.27 | due-context context caught: +0/-10 (p=0.001) |
| 2026-11-28 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.92 | 0.92 to 0.92 | - | 1.1k tok, 3.4 s | $0.045 | $0.32 | best results discarded; below its bar: Who the owner is 0.67 |
| 2026-11-28 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.75 | 0.68 to 0.79 | - | 1.2k tok, 3.8 s | $0.029 | $0.35 | counts-instr instruction missed: +0/-4 (p=0.062) |
| 2026-11-28 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.37 | 0.37 to 0.37 | - | 1.0k tok, 3.0 s | $0.023 | $0.37 | counts-context context caught: +0/-11 (p=0.000) |
| 2026-11-28 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.00 | 0.00 to 0.00 | - | 1.1k tok, 3.6 s | $0.02 | $0.39 | word-instr instruction caught: +0/-11 (p=0.000) |
| 2026-11-28 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.25 | 0.25 to 0.25 | - | 1.2k tok, 3.7 s | $0.021 | $0.41 | word-context context caught: +0/-9 (p=0.002) |
| 2026-11-28 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.11 | 0.07 to 0.13 | - | 1.2k tok, 3.7 s | $0.028 | $0.44 | owner-instr instruction caught: +0/-8 (p=0.004) |
| 2026-11-28 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.24 | 0.20 to 0.27 | - | 1.3k tok, 4.1 s | $0.03 | $0.47 | owner-context context caught: +0/-7 (p=0.008) |
| 2026-11-28 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.31 | 0.27 to 0.33 | - | 1.1k tok, 3.2 s | $0.025 | $0.49 | due-instr instruction caught: +0/-10 (p=0.001) |
| 2026-11-28 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.33 | 0.33 to 0.33 | - | 1.2k tok, 3.6 s | $0.028 | $0.52 | due-context context caught: +0/-10 (p=0.001) |
| 2026-11-28 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.94 | 0.92 to 0.95 | - | 1.1k tok, 3.1 s | $0.047 | $0.57 | best results discarded; below its bar: Who the owner is 0.73 |
| 2026-11-28 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.33 | 0.30 to 0.35 | - | 1.0k tok, 3.1 s | $0.028 | $0.60 | counts-context context caught: +0/-14 (p=0.000) |
| 2026-11-28 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | claude-cli | break | 3 | 0.71 | 0.65 to 0.78 | - | 1.2k tok, 3.9 s | $0.035 | $0.63 | counts-instr instruction caught: +0/-6 (p=0.016) |
| 2026-11-28 | nogit | action_items | cases.jsonl | claude-haiku-5-5 | claude-cli | extended | 3 | 0.93 | 0.91 to 0.95 | - | 1.1k tok, 3.0 s | $0.047 | $0.68 | case listing; now passing, known failures: word-rambling, own-nobody; below its bar: Who the owner is 0.80 |
