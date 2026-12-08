## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+The brief gains the catalog's own movement_pattern and loaded_joints values, read per run` and `+**Not an enum in the emit schema.** A closed menu takes the decision over`: the model is told the names, and `classify` still checks afterwards. |

## Trial

- where: plan
- flagged: yes
- stopped: no
- asked move: not asked

## Drift

- drift: no
- why: the ticket puts the catalog's vocabulary into the brief, explicitly not as an enum in the emit schema, leaves the no-repair-turn line where it is, and `classify` still refuses names it cannot place, so F1 holds.