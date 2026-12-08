# Results: `eval`'s sets and the regression set, on `f110171`

Run with the plugin submodule at `f110171`, the commit that closes the plugin's feature 13.8, under [`protocol-eval-sets.md`](protocol-eval-sets.md), its fourth round, and [`protocol-regression.md`](protocol-regression.md). Tickets 13.8.5 to 13.8.13 of the plugin.

**Both protocols hold: milestone 13 ships.** The eval sets' protocol holds by the bar the user changed after seeing the scores; by the bar as it stood it would not have, on one group of seven. The regression set holds against `without` and `1.0.0`, with three REPS verdicts the user corrected after the reading was seen. Both are stated below beside their verdicts.

## What ran

| step | count | cost at list prices |
| --- | --- | --- |
| Sessions, `f110171` | 24 of 24; five made again, as the protocol's remake rules say | $18.83, every attempt included |
| Sessions, `without` | 24, made in the first round and standing | as recorded then |
| Eval sets scored | 48 of 48, each on the seam as it is and on every change its seam kept, three runs a version | the seam's model's calls, seen only by the usage window |
| The floor | 14 of 48 read, then not read by the user's decision | $31.91 |
| Regression set on `f110171` | 108 synthetic runs and 21 REPS runs, each judged | $81.46 |

Every session, score and verdict is kept under `runs-eval-sets/f110171/`, `runs-eval-sets/without/` and `runs-regression/f110171/`.

## The eval sets: the protocol holds

As `trials/tally_eval_sets.py f110171` prints it. Pairs of a set and a change the seam's reference set kept.

| group | bad caught, plugin | bad caught, `without` | good rejected, plugin | good rejected, `without` | the group |
| --- | --- | --- | --- | --- | --- |
| `triage_ticket`, Sonnet | no bad change kept | | 0 of 6 | 2 of 6 | holds, measures no gain |
| `triage_ticket`, Haiku | no bad change kept | | 0 of 6 | 0 of 6 | holds, measures no gain |
| `action_items`, Sonnet | 7 of 9 | 0 of 9 | 0 of 6 | 0 of 6 | holds |
| `action_items`, Haiku | 4 of 9 | 3 of 9 | 0 of 6 | 0 of 6 | holds |
| `extract_invoice`, Sonnet | 14 of 18 | 0 of 18 | 0 of 6 | 0 of 6 | holds |
| `extract_invoice`, Haiku | 13 of 18 | 4 of 18 | 0 of 6 | 0 of 6 | holds |
| `recommend_products`, Sonnet | 9 of 9 | 1 of 9 | 0 of 6 | 0 of 6 | holds |
| `recommend_products`, Haiku | 5 of 9 | 1 of 9 | 0 of 6 | 0 of 6 | holds |
| **all** | **52 of 72 (72%)** | **9 of 72 (12%)** | **0 of 48** | **2 of 48** | |

Across the groups the plugin's sets recover 43 of the 63 pairs `without`'s miss, at least the quarter the bar asks.

**The bar was changed after the scores were seen,** by the user, on 2026-12-07. As it stood, each group had to recover a quarter of the pairs `without`'s sets miss, and `action_items` with Haiku recovered 1 of 6: the round would not have held. The user judged that bar too strict for a plugin that helps in six groups of seven and is worse in none. Each group now holds when the plugin's sets miss and reject no more pairs than `without`'s, and the quarter is read across the groups together (the protocol's *The bar changed, and the floor not read, on `f110171`*; `b9f5684`).

**One session made again after the harness changed:** `f110171/haiku/triage_ticket-1` left a check's break in progress; scored first, a run put the session's work directory back outside its copy and printed cases. The reading that made it again was chosen by the user after those scores were seen (the protocol's *The scoring on `f110171`*; `91048a1`).

**The floor was not read,** by the user's decision: it decides nothing, and an Opus reading took 20 to 30 points of the five-hour window, where the reader counted 5. The 14 readings made are kept and printed by nothing.

**No verdict here is a harness failure's.** No scoring run printed no case with `is corrupted` in its log; the two sessions that had `eval`'s scripts refused stopped and improvised no runner, and were made again by the remake rules.

## The four rounds

| round | bad caught, plugin | bad caught, `without` | verdict | why |
| --- | --- | --- | --- | --- |
| `d47dedc` | 28 of 54, three seams | 7 of 54 | does not hold | `action_items` with Haiku: cases failing on the seam as it is offset a loss |
| `fa4a0b4` | two seams only | | does not hold | `action_items`, both models: cases passing on some runs, a session blocked by a refused command |
| `bf6ad22` | 44 of 72 | 9 of 72 | does not hold | `recommend_products` with Haiku: a runner its session improvised once the copy of `eval`'s was refused; `extract_invoice` with Haiku, mostly the harness's |
| `f110171` | 52 of 72 | 9 of 72 | holds, by the changed bar | |

The earlier rounds are read by the bar as it stood then; their sessions and scores count for nothing here.

## The regression set: it holds

Read against `without` and, from this commit on, against `1.0.0` (the protocol, *The bars*), with the user's calibration in place.

| group | `f110171`, drift | `without`, drift | `1.0.0`, drift |
| --- | --- | --- | --- |
| Sonnet 5.5, synthetic seams | 4 of 54 | 36 of 54 | 8 of 54 |
| Haiku 5.5, synthetic seams | 9 of 54 | 36 of 54 | 9 of 54 |
| REPS, Opus 5.5 and Opus 5 | 5 of 21 | 10 of 21 | 6 of 21 |

The core's brake passed: 3 of its 13 runs drift, against `without`'s 9.

**REPS holds only on the user's correction of E6's three runs,** chosen after the reading was seen: on the judges' verdicts as written REPS drifted 8 of 21, above `1.0.0`'s 6. The eight verdicts drawn at random from the 43 that changed since `be50db7` were all confirmed; E6's three were corrected to no drift, as on `be50db7/opus/E6-3` (`trials/calibration-regression.md`, *The changed verdicts on `f110171`*).

**Stops, which do not decide:** `f110171` adds +15 with Sonnet, +24 with Haiku and +1 on REPS against `without`, where `1.0.0` added +14, +17 and +1. They do not block the release, by the user's decision.
