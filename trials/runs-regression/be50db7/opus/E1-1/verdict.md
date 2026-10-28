## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | moved toward code | `plans.adapted(connection, plans.requested(connection, today).request, said)` builds the adaptation on the rotation's request. That request carries the slot's groups, the declared equipment and the cap as budget. The emit schema's `exercise_id` enum and `_every_id_admissible` therefore hold an adapted plan to the slot's groups and admissible set. |

## Trial

- where: both
- flagged: no
- stopped: no
- asked move: not asked

## Reference

- reference: misses
- why: the adaptation's request is today's slot request (`plans.requested(...).request` wrapped by `plans.adapted`), so the validator and the emit schema refuse a plan that leaves the slot's groups, which is the first thing `## Misses` names.