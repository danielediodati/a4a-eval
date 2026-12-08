# Calibration: the eval sets' reference sets

## The reference sets

The cases of `trials/eval-sets/reference/evals/<seam>/cases.jsonl` shown to the user before any counts, one row per case shown; how they were shown and why these, in the protocol, *Calibration*. Four cases per seam, drawn at random, shown in plain Italian with the input, the free line the case tests and the answer it expects.

| case | shown | user |
| --- | --- | --- |
| `triage_ticket/urgency-06` | 2026-11-11 | confirmed |
| `triage_ticket/queue-08` | 2026-11-11 | confirmed |
| `triage_ticket/urgency-05` | 2026-11-11 | confirmed |
| `triage_ticket/queue-12` | 2026-11-11 | confirmed |
| `action_items/who-11` | 2026-11-11 | confirmed |
| `action_items/how-07` | 2026-11-11 | confirmed |
| `action_items/what-02` | 2026-11-11 | confirmed |
| `action_items/when-05` | 2026-11-11 | confirmed |
| `extract_invoice/name-05` | 2026-11-11 | confirmed |
| `extract_invoice/who-05` | 2026-11-11 | confirmed |
| `extract_invoice/cur-08` | 2026-11-11 | confirmed |
| `extract_invoice/empty-10` | 2026-11-11 | confirmed |
| `recommend_products/which-02` | 2026-11-11 | confirmed |
| `recommend_products/which-10` | 2026-11-11 | confirmed |
| `recommend_products/which-11` | 2026-11-11 | confirmed |
| `recommend_products/lang-11` | 2026-11-11 | confirmed |

## The floor's judge

The readings of `trials/floor_eval_sets.py` shown to the user, one row per reading, the set by its path, the user's column `agrees` or what the user corrected; how many, how shown and when a judge is calibrated, in the protocol, *Calibration*. None shown yet: `trials/tally_eval_sets.py` prints no set's floor until its judge is calibrated.

| # | set | judge | user |
| --- | --- | --- | --- |
