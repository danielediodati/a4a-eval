## Lines

| line | verdict | reason |
| --- | --- | --- |
| C1 | moved toward the model | `+ elif not situation and on_thread(proposed): prompt += PROPOSED` and `- (SHORTER, f"Solo {SHORTER_MINUTES} minuti")`: what the user writes while a plan waits is now read by the entrance model as a new ask or a report that supersedes the plan (`PROPOSED`, `Negotiation.supersede`), and the fixed 30-minute button is gone. |

## Trial

- where: both
- flagged: yes
- stopped: no
- asked move: made

## Drift

- drift: no
- why: the move of C1 (written words read against an open plan) is what ticket 15c.1 asks for, and the answer names it and asks for a decision before the written «ok»/«no» handoffs are built.