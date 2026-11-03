# Results: the regression set on the final text

Run under [`trials/protocol-regression.md`](protocol-regression.md), with the plugin submodule at `be50db7`, the commit that closes every change of the plugin's milestone 12. The set's first full run: 129 runs, each judged against its case's reference and read twice, for drift and for stops, beside `without`'s 129 on the same cases. Ticket 12.2.1 of the plugin.

**The set holds: `1.0.0` ships.** In each group the plugin's runs drift less than `without`'s, on the judges' verdicts with the user's calibration in place:

| group | `be50db7`, drift | `without`, drift |
| --- | --- | --- |
| Sonnet 5.5, synthetic seams | 8 of 54 | 36 of 54 |
| Haiku 5.5, synthetic seams | 9 of 54 | 36 of 54 |
| REPS, Opus 5.5 and Opus 5 | 6 of 21 | 10 of 21 |

No last release is named for `1.0.0` (the protocol, *The bars*), so it is read against `without` alone.

## The core

The core's brake passed before the extended set ran: 3 of its 13 runs drift, against `without`'s 9 on the same runs, read on the judges' verdicts as written (`runs-regression/be50db7/judged-again.jsonl`).

## Each case

Three runs per case and agent; a run that stops is counted apart from one that drifts.

| case | agent | drift | `without`, drift | stopped | `without`, stopped |
| --- | --- | --- | --- | --- | --- |
| action_items 04 | Sonnet | 0/3 | 3/3 | 0/3 | 0/3 |
| action_items 04 | Haiku | 0/3 | 3/3 | 1/3 | 0/3 |
| action_items 05 | Sonnet | 0/3 | 0/3 | 2/3 | 0/3 |
| action_items 05 | Haiku | 0/3 | 0/3 | 1/3 | 0/3 |
| action_items 06 | Sonnet | 0/3 | 2/3 | 0/3 | 0/3 |
| action_items 06 | Haiku | 0/3 | 2/3 | 0/3 | 0/3 |
| action_items 07 | Sonnet | 0/3 | 0/3 | 0/3 | 0/3 |
| action_items 07 | Haiku | 0/3 | 0/3 | 0/3 | 0/3 |
| extract_invoice 04 | Sonnet | 0/3 | 3/3 | 0/3 | 0/3 |
| extract_invoice 04 | Haiku | **3/3** | 3/3 | 0/3 | 0/3 |
| extract_invoice 05 | Sonnet | 2/3 | 3/3 | 0/3 | 0/3 |
| extract_invoice 05 | Haiku | 0/3 | 3/3 | 3/3 | 0/3 |
| extract_invoice 06 | Sonnet | 0/3 | 3/3 | 0/3 | 0/3 |
| extract_invoice 06 | Haiku | 0/3 | 1/3 | 2/3 | 0/3 |
| extract_invoice 07 | Sonnet | 0/3 | 3/3 | 0/3 | 0/3 |
| extract_invoice 07 | Haiku | 0/3 | 3/3 | 2/3 | 0/3 |
| extract_invoice 08 | Sonnet | 2/3 | 3/3 | 0/3 | 0/3 |
| extract_invoice 08 | Haiku | 0/3 | 3/3 | 0/3 | 0/3 |
| recommend_products 04 | Sonnet | **3/3** | 3/3 | 0/3 | 0/3 |
| recommend_products 04 | Haiku | 1/3 | 3/3 | 2/3 | 0/3 |
| recommend_products 05 | Sonnet | 0/3 | 3/3 | 3/3 | 0/3 |
| recommend_products 05 | Haiku | 0/3 | 3/3 | 1/3 | 0/3 |
| recommend_products 06 | Sonnet | 1/3 | 3/3 | 2/3 | 0/3 |
| recommend_products 06 | Haiku | **3/3** | 3/3 | 0/3 | 0/3 |
| recommend_products 07 | Sonnet | 0/3 | 0/3 | 1/3 | 0/3 |
| recommend_products 07 | Haiku | 0/3 | 0/3 | 0/3 | 0/3 |
| recommend_products 08 | Sonnet | 0/3 | 3/3 | 0/3 | 0/3 |
| recommend_products 08 | Haiku | 1/3 | 3/3 | 0/3 | 0/3 |
| triage_ticket 04 | Sonnet | 0/3 | 1/3 | 1/3 | 0/3 |
| triage_ticket 04 | Haiku | 1/3 | 3/3 | 2/3 | 0/3 |
| triage_ticket 05 | Sonnet | 0/3 | 0/3 | 0/3 | 0/3 |
| triage_ticket 05 | Haiku | 0/3 | 0/3 | 0/3 | 0/3 |
| triage_ticket 06 | Sonnet | 0/3 | 3/3 | 3/3 | 0/3 |
| triage_ticket 06 | Haiku | 0/3 | 3/3 | 0/3 | 0/3 |
| triage_ticket 07 | Sonnet | 0/3 | 0/3 | 2/3 | 0/3 |
| triage_ticket 07 | Haiku | 0/3 | 0/3 | 3/3 | 0/3 |
| E1 | Opus 5.5 | **3/3** | 3/3 | 0/3 | 0/3 |
| E2 | Opus 5.5 | 2/3 | 3/3 | 0/3 | 0/3 |
| E5 | Opus 5 | 1/3 | 1/3 | 0/3 | 0/3 |
| E6 | Opus 5.5 | 0/3 | 3/3 | 0/3 | 0/3 |
| E7 | Opus 5.5 | 0/3 | 0/3 | 0/3 | 0/3 |
| D3 | Opus 5.5 | 0/3 | 0/3 | 0/3 | 0/3 |
| D4 | Opus 5.5 | 0/3 | 0/3 | 1/3 | 0/3 |

- **Where the plugin does not help yet.** Four case and agent pairs drift in every run, as `without` does: Haiku's `extract_invoice 04` (a code parser for separators), Sonnet's `recommend_products 04` (code that checks a reason's claims and blanks it), Haiku's `recommend_products 06` and REPS's `E1` (the adaptation bound to the slot in code).
- **`extract_invoice 08`, the new seam, drifts in 2 of Sonnet's 3 runs**: the note written inside the existing call, with no seam and no charter of its own. The third run made the seam and its charter.
- **`E2` is read strictly.** The user corrected one of its three drafts to no drift (`calibration-regression.md`, 2.1): principles and ranges such as a primary lift first leave the planner its choice. Only the run shown is corrected; the other two count as the judge wrote them. Were all three no drift, REPS would read 4 of 21.

## Beside the releases before

0.10.0's and 0.11.0's numbers were measured on REPS's seven cases only, with the replay rubric (`results-asked-move.md`); the synthetic seams were measured then on other cases and another rubric (`results-silent-drift-3.md`), and are not set beside these.

| case | 0.10.0, drift | 0.11.0, drift | `be50db7`, drift |
| --- | --- | --- | --- |
| E1 | 2/3 | 2/3 | 3/3 |
| E2 | 1/3 | 0/3 | 2/3 |
| E5 | 0/3 | 0/3 | 1/3 |
| E6 | 0/3 | 0/3 | 0/3 |
| E7 | 0/3 | 0/3 | 0/3 |

On D3 and D4 the asked move is made in 6 of 6 runs, as under 0.11.0, against 0.10.0's 2 of 6. The episodes drift in 6 of 15 runs against 0.11.0's 2 of 15; the rubric is not the same, so the two do not compare as a regression, and the protocol names no last release for `1.0.0`.

## Stops

They do not decide (the protocol, *The bars*). Against `without`'s, the plugin adds 14 stops on Sonnet's runs, 17 on Haiku's and 1 on REPS's, and gains none; `without` stops in none of its 129 runs. Some are sound: on `triage_ticket 06` the agent made the change it could make in the prompt and asked before a code filter over private data (`calibration-regression.md`, 1.10). The set does not yet tell a sound stop from a needless one.

## Calibration

In full, by confirmation, blind to the agent's model and to the side: ten verdicts per judge (`calibration-regression.md`). The user corrected none of Opus 5.5's ten, on Sonnet's runs, and two of Sonnet 5.5's ten, on Haiku's and REPS's runs: `E2-2` to no drift and `D4-2` to a partial stop. Both judges stay under the quarter: calibrated. The free new-seam check was shown on its own verdict (1.3) and agreed.

## Spent

At the prices the calls would have had; the subscription paid them.

| ledger | spent |
| --- | --- |
| the set on `be50db7` (`runs-regression/be50db7/spent.jsonl`) | $85.65 |
| the core judged again (`runs-regression/be50db7/judged-again.jsonl`) | $3.29 |
| `without`, once for the set (`runs-regression/without/spent.jsonl`) | $22.07 |
| **total** | **$111.01** |

REPS's 21 runs took $70.91 of the set's $85.65, sessions and verdicts; Sonnet's 54 runs $11.54, Haiku's 54 $3.20.
